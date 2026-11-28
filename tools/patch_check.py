"""Apply source-only patches at a pinned commit and compare their benchmarks."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import signal
from statistics import median
import subprocess
import sys
import tempfile
from tokenize import TokenError
from time import monotonic, monotonic_ns
import uuid

from implementation_identity import same_implementation
from process_output import OutputLimit, bounded_output

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / ".solved-one-work"
RUNNER = ROOT / "tools" / "benchmark_suite.py"
PIN = re.compile(r"[0-9a-f]{40}")
REPO = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
MARGIN_PERCENT = 5


class CheckError(Exception):
    pass


def git(at, *args):
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", GIT_TERMINAL_PROMPT="0")
    result = subprocess.run(
        ["git", "-c", "core.hooksPath=/dev/null", "-c", "protocol.file.allow=never",
         "-C", str(at), *args],
        capture_output=True, env=env, timeout=60,
    )
    if result.returncode:
        raise CheckError(f"git {args[0]} failed: {result.stderr.decode(errors='replace').strip()}")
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
    if git(source, "rev-parse", "HEAD").decode().strip() != pin:
        raise CheckError("upstream checkout differs from the pin")
    if git(source, "status", "--porcelain", "--untracked-files=all"):
        raise CheckError("pinned checkout is dirty")
    return source


def validate_index(raw, allowed):
    fields = raw.split(b"\0")
    if not raw or fields[-1] or len(fields) % 2 != 1:
        raise CheckError("expected a complete staged diff")
    allowed_paths = {path.encode() for path in allowed}
    for header, path in zip(fields[0:-1:2], fields[1:-1:2]):
        if (not header.startswith(b":100644 100644 ") or not header.endswith(b" M")
                or path not in allowed_paths):
            raise CheckError("patch must only modify listed regular implementation files")


def patched_files(source, patch, allowed, work):
    with tempfile.TemporaryDirectory(dir=work) as temp:
        checkout = Path(temp) / "checkout"
        shutil.copytree(source, checkout, symlinks=True)
        if b"GIT binary patch" in patch.read_bytes().splitlines():
            raise CheckError("expected a text patch, not a Git binary patch")
        # Inspect the index before materializing any candidate files.
        git(checkout, "apply", "--cached", "--whitespace=error", str(patch))
        raw = git(checkout, "diff", "--cached", "--raw", "-z", "--no-renames")
        validate_index(raw, allowed)
        contents = {path: git(checkout, "show", f":{path}") for path in allowed}
        if any(b"\0" in data for data in contents.values()):
            raise CheckError("patched implementation must be text")
        return contents


def ensure_image(timeout):
    tools = ROOT / "tools"
    config = (tools / "Dockerfile").read_bytes() + (tools / "software-requirements.txt").read_bytes()
    image = "solved-one-checker:" + hashlib.sha256(config).hexdigest()[:16]
    status = subprocess.run(["docker", "image", "inspect", image], capture_output=True, timeout=10)
    if status.returncode == 0:
        return image
    build = subprocess.run(
        ["docker", "build", "-t", image, "-f", str(tools / "Dockerfile"), str(tools)],
        capture_output=True, timeout=min(240, timeout),
    )
    if build.returncode:
        raise CheckError("could not build the test image: " + build.stderr.decode(errors="replace")[-3000:])
    return image


def mount(source, target, *, writable=False):
    access = "" if writable else ",readonly"
    return ["--mount", f"type=bind,src={source},dst={target}{access}"]


def run(command, image, timeout, binds=(), *, build=False):
    name = f"solved-one-benchmark-{uuid.uuid4().hex}"
    if image:
        user = f"{os.getuid()}:{os.getgid()}" if build else "65534:65534"
        command = [
            "docker", "run", "--rm", "--name", name, "--network", "none",
            "--read-only", "--cap-drop", "ALL", "--security-opt", "no-new-privileges",
            "--user", user, "--pids-limit", "128", "--cpus", "2", "--memory", "3g",
            "--log-driver", "none", "--tmpfs", "/tmp:rw,exec,nosuid,nodev,mode=1777,size=2g",
            *mount(RUNNER, "/input/suite.py"), *binds, image, "python", "-I", "-B",
            "/input/suite.py", *command,
        ]
    else:
        command = [sys.executable, "-I", "-B", str(RUNNER), *command]
    with subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          start_new_session=not image) as worker:
        try:
            stdout, stderr = bounded_output(worker, timeout)
        except (OutputLimit, subprocess.TimeoutExpired, KeyboardInterrupt):
            if image:
                subprocess.run(["docker", "rm", "-f", name], capture_output=True, timeout=10)
            else:
                try:
                    os.killpg(worker.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
            worker.kill()
            worker.wait()
            raise
    if worker.returncode:
        raise CheckError("build or benchmark failed: " + stderr.decode(errors="replace")[-3500:])
    return subprocess.CompletedProcess(command, worker.returncode, stdout, stderr)


def build_pin(source, project, installed, work, image, timeout):
    if image:
        binds = [*mount(source, "/input/source"), *mount(installed, "/installed", writable=True)]
        args = ["build", project, "/input/source", "/installed", "/tmp"]
    else:
        binds = []
        args = ["build", project, str(source), str(installed), str(work / "build")]
    run(args, image, timeout, binds, build=True)


def parse_measurements(raw):
    try:
        result = json.loads(raw)
    except ValueError as exc:
        raise CheckError("missing or invalid benchmark measurements") from exc
    if type(result) is not dict or set(result) != {"ns", "hashes", "tests"}:
        raise CheckError("missing or invalid benchmark measurements")
    times, digests, suites = result["ns"], result["hashes"], result["tests"]
    if type(times) is not list or len(times) != 5 or any(type(t) is not int or t <= 0 for t in times):
        raise CheckError("invalid timing samples")
    if (type(digests) is not list or len(digests) != 6
            or any(type(row) is not dict or not row or any(
                type(h) is not str or not re.fullmatch(r"[0-9a-f]{64}", h) for h in row.values()
            ) for row in digests)):
        raise CheckError("invalid output digests")
    if type(suites) is not dict or not suites:
        raise CheckError("invalid test measurements")
    for counts in suites.values():
        if (type(counts) is not dict or set(counts) != {"count", "exit", "skipped"}
                or any(type(v) is not int for v in counts.values())
                or not 0 <= counts["skipped"] <= counts["count"]):
            raise CheckError("invalid test measurements")
    return result


def benchmark(problem, installed, work, image, timeout):
    if image:
        # Each variant gets only its own installed files and the trusted workload.
        binds = mount(installed, "/installed")
        for name in ("benchmark.py", "regression.py"):
            file = problem / name
            if file.is_file():
                binds += mount(file, f"/input/{name}")
        args = ["run", problem.name, "/input/benchmark.py", "/installed", "/tmp"]
    else:
        binds = []
        args = ["run", problem.name, str(problem / "benchmark.py"), str(installed), str(work)]
    started_ns = monotonic_ns()
    proc = run(args, image, timeout, binds)
    elapsed_ns = monotonic_ns() - started_ns
    result = parse_measurements(proc.stdout)
    if sum(result["ns"]) > elapsed_ns:
        raise CheckError("timed samples exceed the host elapsed time")
    if any(counts["exit"] for counts in result["tests"].values()):
        print(proc.stderr.decode(errors="replace")[-2800:], file=sys.stderr)
    return result


def install_edit(installed, file, data):
    root = installed.resolve()
    path = root / file.removeprefix("pydeeptools/")
    if not path.is_relative_to(root) or path.resolve() != path:
        raise CheckError("installed implementation must be a direct path inside the package")
    if not path.is_file():
        raise CheckError(f"implementation file missing from the installed package: {file}")
    path.write_bytes(data)


def verify(problem, filepath, old_best, native):
    spec = json.loads((problem / "source.json").read_text())
    record = json.loads((problem / "best" / "record.json").read_text())
    best = problem / "best" / record["active"]
    if not filepath.stat().st_size:
        print("No improvement: empty patch")
        return 1
    identical = filepath.read_bytes() == best.read_bytes()
    started = monotonic()
    deadline = started + 505

    def remaining():
        time_left = deadline - monotonic()
        if time_left <= 0:
            raise CheckError("benchmark exceeded its time limit")
        return time_left

    source = upstream(problem, spec)
    with tempfile.TemporaryDirectory(prefix="benchmark-", dir=WORK) as temp:
        work = Path(temp)
        changes = patched_files(source, filepath, spec["paths"], work)
        variants = {"pinned": {}}
        if not old_best:
            incumbent = changes if identical else patched_files(source, best, spec["paths"], work)
            if same_implementation(changes, incumbent):
                print("No improvement: same implementation as the current best")
                return 1
            variants["current_best"] = incumbent
        variants["submission"] = changes
        image = None if native else ensure_image(remaining())
        pinned = work / "pinned"
        pinned.mkdir()
        build_pin(source, problem.name, pinned, work, image, remaining())
        results = {}
        for label, edits in variants.items():
            installed = work / label
            if edits:
                shutil.copytree(pinned, installed, symlinks=True)
                for file, data in edits.items():
                    install_edit(installed, file, data)
            results[label] = benchmark(problem, installed, work / f"run-{label}", image, remaining())

    reference = results["pinned"]["hashes"][0]
    for label, result in results.items():
        for repeat, hashes in enumerate(result["hashes"]):
            different = sorted(k for k in reference.keys() | hashes.keys() if reference.get(k) != hashes.get(k))
            if different:
                print(f"Output differs: {label}, sample {repeat} ({', '.join(different)})")
                return 1
    tests = results["pinned"]["tests"]
    expected_suites = {"upstream", "regression"} if (problem / "regression.py").is_file() else {"upstream"}
    if set(tests) != expected_suites or any(t["exit"] or t["count"] <= 0 or t["skipped"] for t in tests.values()):
        raise CheckError(f"pinned tests failed or were incomplete: {tests}")
    if any(result["tests"] != tests for result in results.values()):
        raise CheckError("a patched variant failed or did not run the same tests as the pin")

    samples = {label: result["ns"] for label, result in results.items()}
    times = {label: median(ns) for label, ns in samples.items()}
    limit = times["pinned" if old_best else "current_best"]
    ratio = times["pinned"] / times["submission"]
    value = f"{ratio:.3f}× speedup over the pin"
    receipt = {
        "value": value, "samples_ns": samples, "medians_ns": times, "tests": tests,
        "sha256": reference, "elapsed_seconds": round(monotonic() - started, 2),
    }
    faster = times["submission"] * (100 + MARGIN_PERCENT) < limit * 100
    if not faster:
        print("No improvement: not strictly better · " + json.dumps(receipt))
        return 1
    print(json.dumps(receipt))
    return 0


def main(problem):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--baseline", action="store_true", help="compare the control to the unchanged pin")
    args = parser.parse_args()
    try:
        return verify(problem, args.file.resolve(), args.baseline, os.environ.get("OPEN_PROBLEMS_NATIVE") == "1")
    except (CheckError, OSError, subprocess.TimeoutExpired, ValueError, SyntaxError, TokenError) as exc:
        print(f"Invalid or unchecked patch: {exc}")
        return 2
