"""Apply a source-only patch at a pinned commit and run the problem's tests."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import sys
import tempfile
from urllib.request import urlopen
import uuid

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / ".open-problems-work"
IMAGE = "open-problems-checker:local"
PIN = re.compile(r"[0-9a-f]{40}")
REPO = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")


class CheckError(Exception):
    pass


def git_env():
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", GIT_TERMINAL_PROMPT="0")
    return env


def git(at, *args):
    result = subprocess.run(
        ["git", "-c", "core.hooksPath=/dev/null", "-c", "protocol.file.allow=never",
         "-C", str(at), *args],
        capture_output=True, env=git_env(), timeout=90,
    )
    if result.returncode:
        raise CheckError(f"git {args[0]} failed")
    return result.stdout


def upstream(problem, spec):
    """Fetch a reviewed upstream pin once per local working directory."""
    source = WORK / "upstream" / problem.name
    source.mkdir(parents=True, exist_ok=True)
    pin, project = spec["pin"], spec["upstream"]
    if not (PIN.fullmatch(pin) and REPO.fullmatch(project)):
        raise CheckError("invalid upstream pin")
    if not (source / ".git").exists():
        git(source, "init", "-q")
    try:
        actual = git(source, "rev-parse", "HEAD").decode().strip()
    except CheckError:
        actual = ""
    if actual != pin:
        git(source, "fetch", "-q", "--no-tags", "--depth=1", f"https://github.com/{project}.git", pin)
        git(source, "checkout", "-q", "--detach", "FETCH_HEAD")
    if spec.get("submodules"):
        git(source, "submodule", "update", "--init", "--recursive", "--depth=1")
    if git(source, "rev-parse", "HEAD").decode().strip() != pin:
        raise CheckError("upstream checkout differs from the pin")
    if git(source, "status", "--porcelain", "--untracked-files=all"):
        raise CheckError("pinned checkout is dirty")
    return source


def apply_patch(source, patch, allowed):
    git(source, "update-index", "--refresh")
    git(source, "apply", "--index", "--whitespace=error", str(patch))
    fields = git(source, "diff", "--cached", "--raw", "-z", "--no-renames").split(b"\0")
    edits = list(zip(fields[0:-1:2], fields[1:-1:2]))
    if not edits or any(
        not header.startswith(b":100644 100644 ") or not header.endswith(b" M")
        or path.decode() not in allowed for header, path in edits
    ):
        raise CheckError("patch must only modify listed regular implementation files")


def positive_patch(problem, spec, dest):
    source = upstream(problem, spec)
    project, pin = spec["control_repository"], spec["control_commit"]
    if not (PIN.fullmatch(pin) and REPO.fullmatch(project)):
        raise CheckError("invalid public control pin")
    git(source, "fetch", "-q", "--no-tags", "--depth=1", f"https://github.com/{project}.git", pin)
    dest.write_bytes(git(source, "diff", "--binary", spec["pin"], pin, "--", *spec["paths"]))


def ensure_image():
    status = subprocess.run(["docker", "image", "inspect", IMAGE], capture_output=True, timeout=10)
    if status.returncode == 0:
        return
    build = subprocess.run(
        ["docker", "build", "-t", IMAGE, "-f", str(ROOT / "tools" / "Dockerfile"), str(ROOT / "tools")],
        timeout=295,
    )
    if build.returncode:
        raise CheckError("could not build the test image")


def fixture_paths(spec, dest):
    dest.mkdir()
    for name, (url, digest) in spec.get("fixtures", {}).items():
        if not url.startswith("https://raw.githubusercontent.com/"):
            raise CheckError("fixture URL is outside the source allowlist")
        with urlopen(url, timeout=15) as response:
            data = response.read(2_000_001)
        if len(data) > 2_000_000 or hashlib.sha256(data).hexdigest() != digest:
            raise CheckError("fixture hash mismatch")
        path = dest / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)


def run_native(command):
    # Native controls may rebuild pinned dependencies on a busy laptop.
    # Give that replay time and keep the entire compiler tree in one group.
    with subprocess.Popen(
        command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, start_new_session=True,
    ) as worker:
        try:
            out, err = worker.communicate(timeout=480)
        except (subprocess.TimeoutExpired, KeyboardInterrupt) as exc:
            try:
                os.killpg(worker.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            worker.communicate()
            if isinstance(exc, KeyboardInterrupt):
                raise
            raise CheckError("native build and tests exceeded 480 seconds") from exc
    return subprocess.CompletedProcess(command, worker.returncode, out, err)


def run_tests(problem, spec, source, output, native):
    runner = ROOT / "tools" / "software_suite.py"
    command = [str(source), str(problem), str(output), spec["suite"]]
    if native:
        proc = run_native([sys.executable, "-B", str(runner), *command])
    else:
        ensure_image()
        name = f"open-problems-{uuid.uuid4().hex}"
        docker = [
            "docker", "run", "--rm", "--name", name, "--network", "none",
            "--read-only", "--cap-drop", "ALL", "--security-opt", "no-new-privileges",
            "--user", "65534:65534", "--pids-limit", "128", "--cpus", "2", "--memory", "3g",
            "--log-driver", "none", "--tmpfs", "/tmp:rw,exec,nosuid,nodev,mode=1777,size=2g",
            "--mount", f"type=bind,src={source},dst=/input/source,readonly",
            "--mount", f"type=bind,src={problem},dst=/input/problem,readonly",
            "--mount", f"type=bind,src={output / 'fixtures'},dst=/input/fixtures,readonly",
            "--mount", f"type=bind,src={runner},dst=/input/suite.py,readonly",
            IMAGE, "python", "-I", "-B", "/input/suite.py",
            "/input/source", "/input/problem", "/tmp", spec["suite"],
        ]
        try:
            proc = subprocess.run(docker, capture_output=True, timeout=270)
        except (subprocess.TimeoutExpired, KeyboardInterrupt):
            subprocess.run(["docker", "rm", "-f", name], capture_output=True, timeout=12)
            raise
    if native and proc.stderr:
        print(proc.stderr.decode(errors="replace")[-3500:], file=sys.stderr)
    if proc.returncode != 0:
        raise CheckError("build or test harness failed")
    try:
        receipt = json.loads(proc.stdout)
        if (set(receipt) != {"suite", "regression"} or any(
            set(tests) != {"passed", "failed", "skipped"}
            or any(type(n) is not int or not 0 <= n < 100_000 for n in tests.values())
            for tests in receipt.values()
        )):
            raise ValueError
    except (ValueError, TypeError, AttributeError) as exc:
        raise CheckError("missing or invalid test totals") from exc
    return receipt


def verify(problem, filepath, baseline, native):
    spec = json.loads((problem / "source.json").read_text())
    record = json.loads((problem / "best" / "record.json").read_text())
    best = problem / "best" / record["active"]
    candidate, incumbent = filepath.read_bytes(), best.read_bytes()
    if not baseline and candidate == incumbent:
        print("No improvement: identical to the incumbent patch")
        return 1
    if not candidate and not baseline:
        raise CheckError("empty patch")
    source = upstream(problem, spec)
    with tempfile.TemporaryDirectory(prefix="patch-", dir=WORK) as tmp:
        scratch = Path(tmp)
        fixture_paths(spec, scratch / "fixtures")
        checkout = scratch / "source"
        shutil.copytree(source, checkout, symlinks=True)
        if candidate:
            apply_patch(checkout, filepath, spec["paths"])
        if not baseline and incumbent:
            print("No improvement: a passing patch is already recorded")
            return 1
        if not native:
            # The container needs only regular source data and pinned submodules.
            for directory, dirs, names in os.walk(checkout):
                if ".git" in dirs:
                    dirs.remove(".git")
                    shutil.rmtree(Path(directory) / ".git")
                if ".git" in names:
                    (Path(directory) / ".git").unlink()
        counts = run_tests(problem, spec, checkout, scratch, native)

    suite, regression = counts["suite"], counts["regression"]
    summary = (
        f"upstream {suite['passed']} pass/{suite['failed']} fail/{suite['skipped']} skip; "
        f"regression {regression['passed']} pass/{regression['failed']} fail"
    )
    if suite["failed"] or suite["passed"] < spec["suite_minimum"]:
        raise CheckError(f"upstream suite failed or incomplete ({summary})")
    if regression["passed"] + regression["failed"] != spec["regression_total"] or regression["skipped"]:
        raise CheckError("focused regression did not run in full")
    if not candidate:
        if not regression["failed"]:
            raise CheckError("pinned baseline no longer reproduces the regression")
    elif regression["failed"]:
        print(f"No improvement: the focused regression still fails ({summary})")
        return 1
    print(json.dumps({
        "value": "Passing patch" if candidate else "Open at pinned commit",
        "settled": bool(candidate), "counts": counts,
    }))
    return 0


def main(problem):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--baseline", action="store_true")
    args = parser.parse_args()
    try:
        return verify(problem, args.file.resolve(), args.baseline, os.environ.get("OPEN_PROBLEMS_NATIVE") == "1")
    except (CheckError, OSError, subprocess.TimeoutExpired, ValueError) as exc:
        print(f"Invalid or unchecked patch: {exc}")
        return 2
