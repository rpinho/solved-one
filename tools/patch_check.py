"""Apply source-only patches at a pinned commit and compare their benchmarks."""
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
from tokenize import TokenError
from time import monotonic, monotonic_ns
import uuid
from zipfile import BadZipFile, ZIP_STORED, ZipFile

from implementation_identity import same_implementation
from paired_timing import OutputMismatch, collect, speedup_value, timing_decision
from process_output import OutputLimit, bounded_output

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / ".solved-one-work"
RUNNER = ROOT / "tools" / "benchmark_suite.py"
RUNTIME = ROOT / "tools" / "benchmark_runtime.py"
PIN = re.compile(r"[0-9a-f]{40}")
REPO = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
OUTPUT_FILE_LIMIT = 128 * 1024**2
OUTPUT_NAME = re.compile(r"[A-Za-z0-9_.-]{1,80}")


class CheckError(Exception):
    pass


def timeout_seconds(problem):
    # Perceval runs 1,280 pairs of circuits in each fresh process.
    if problem.name == "perceval-probabilities":
        return 45 * 60
    # A hosted BigWig pin replay exhausted the 625 s total budget with a
    # pinned sample still running. Allow headroom for the full fresh-block run.
    return 840 if problem.name == "deeptools-bigwig" else 505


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


def run(command, image, timeout, binds=(), *, build=False, seed=None):
    name = f"solved-one-benchmark-{uuid.uuid4().hex}"
    env = {"PATH": os.environ["PATH"], "PYTHONHASHSEED": "0"}
    if image:
        user = f"{os.getuid()}:{os.getgid()}" if build else "65534:65534"
        sample_options = ["-i", "--ulimit", f"fsize={OUTPUT_FILE_LIMIT}"] if seed is not None else []
        command = [
            "docker", "run", "--rm", "--name", name, "--network", "none",
            "--read-only", "--cap-drop", "ALL", "--security-opt", "no-new-privileges",
            "--user", user, "--pids-limit", "128", "--cpus", "2", "--memory", "3g",
            "--log-driver", "none", "--tmpfs", "/tmp:rw,exec,nosuid,nodev,mode=1777,size=2g",
            "--env", "PYTHONHASHSEED=0", *sample_options,
            *mount(RUNTIME, "/input/runtime.py"), *mount(RUNNER, "/input/suite.py"),
            *binds, image, "python", "-s", "-P", "-B", "/input/runtime.py", "/input/suite.py", *command,
        ]
        env = None
    else:
        command = [sys.executable, "-s", "-P", "-B", str(RUNTIME), str(RUNNER), *command]
    stdin = subprocess.DEVNULL if seed is None else subprocess.PIPE
    with subprocess.Popen(command, stdin=stdin, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          start_new_session=not image, env=env) as worker:
        started_ns = None

        def release(chunk):
            nonlocal started_ns
            if chunk != b"\x01":
                raise CheckError("invalid benchmark readiness signal")
            started_ns = monotonic_ns()
            worker.stdin.write(seed)
            worker.stdin.close()

        try:
            stdout, stderr = bounded_output(worker, timeout, first_stdout=release if seed is not None else None)
            elapsed_ns = monotonic_ns() - started_ns if started_ns is not None else None
        except (CheckError, OSError, OutputLimit, subprocess.TimeoutExpired, KeyboardInterrupt):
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
    if seed is not None and (elapsed_ns is None or elapsed_ns <= 0):
        raise CheckError("missing benchmark timing")
    return subprocess.CompletedProcess(command, worker.returncode, stdout, stderr), elapsed_ns


def build(problem, mode, source, installed, work, image, timeout):
    if image:
        binds = [*mount(source, "/input/source"), *mount(installed, "/installed", writable=True)]
        args = [mode, problem.name, "/input/source", "/installed", "/tmp", ""]
    else:
        binds = []
        args = [mode, problem.name, str(source), str(installed), str(work), ""]
    run(args, image, timeout, binds, build=True)


def hash_outputs(output_file):
    if output_file.stat().st_size > OUTPUT_FILE_LIMIT:
        raise CheckError("benchmark output file exceeds its size limit")
    try:
        with ZipFile(output_file) as archive:
            entries = archive.infolist()
            if not 1 <= len(entries) <= 256 or sum(entry.file_size for entry in entries) > OUTPUT_FILE_LIMIT:
                raise CheckError("invalid benchmark output file")
            hashes = {}
            for entry in entries:
                name = entry.filename
                if (not OUTPUT_NAME.fullmatch(name) or name in hashes or entry.compress_type != ZIP_STORED
                        or entry.compress_size != entry.file_size or entry.flag_bits):
                    raise CheckError("invalid benchmark output entry")
                with archive.open(entry) as payload:
                    hashes[name] = hashlib.file_digest(payload, "sha256").hexdigest()
            return hashes
    except BadZipFile as exc:
        raise CheckError("invalid benchmark output file") from exc


def parse_tests(raw):
    result = json.loads(raw)
    if type(result) is not dict or set(result) != {"tests"}:
        raise CheckError("invalid test measurements")
    suites = result["tests"]
    if type(suites) is not dict or not suites:
        raise CheckError("invalid test measurements")
    for counts in suites.values():
        if (type(counts) is not dict or set(counts) != {"count", "exit", "skipped"}
                or any(type(value) is not int for value in counts.values())
                or not 0 <= counts["skipped"] <= counts["count"]):
            raise CheckError("invalid test measurements")
    return suites


def benchmark(problem, installation, work, image, timeout, *, seed=None):
    installed, compiled = installation
    mode = "tests" if seed is None else "sample"
    if image:
        binds = mount(installed, "/installed")
        for name in ("benchmark.py", "regression.py"):
            file = problem / name
            if file.is_file():
                binds += mount(file, f"/input/{name}")
        if compiled:
            binds += mount(compiled, "/compiled")
        args = [mode, problem.name, "/input/benchmark.py", "/installed", "/tmp",
                "/compiled" if compiled else ""]
    else:
        binds = []
        args = [mode, problem.name, str(problem / "benchmark.py"), str(installed), str(work),
                str(compiled) if compiled else ""]
    if seed is not None:
        work.mkdir(parents=True, exist_ok=True)
        output_file = work / "outputs.zip"
        output_file.touch(exist_ok=False)
        if image:
            # Only this host-owned file is writable from the worker.
            output_file.chmod(0o666)
            binds += mount(output_file, "/outputs.zip", writable=True)
        args.append("/outputs.zip" if image else str(output_file))
        _, elapsed_ns = run(args, image, timeout, binds, seed=seed)
        return elapsed_ns, hash_outputs(output_file)
    proc, _ = run(args, image, timeout, binds)
    result = parse_tests(proc.stdout)
    if any(counts["exit"] for counts in result.values()):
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


def prepare_installations(source, problem, work, image, variants, remaining):
    pinned = work / "pinned"
    pinned.mkdir()
    build(problem, "build", source, pinned, work / "build-pin", image, remaining())
    installations = {}
    for label, edits in variants.items():
        installed = work / label
        if edits:
            shutil.copytree(pinned, installed, symlinks=True)
            for file, data in edits.items():
                install_edit(installed, file, data)
        else:
            installed = pinned
        compiled = None
        if problem.name == "spglib-hall":
            compiled = work / f"compiled-{label}"
            compiled.mkdir()
            build(problem, "compile", installed, compiled, work / f"build-{label}", image, remaining())
        installations[label] = installed, compiled
    return installations


def measure(problem, installations, work, image, remaining):
    def sample(label, seed):
        with tempfile.TemporaryDirectory(prefix="sample-", dir=work) as scratch:
            return benchmark(problem, installations[label], Path(scratch), image, remaining(), seed=seed)

    return collect(list(installations), sample)


def verify(problem, filepath, old_best, native, *, timing_control=False):
    spec = json.loads((problem / "source.json").read_text())
    record = json.loads((problem / "best" / "record.json").read_text())
    best = problem / "best" / record["active"]
    if not filepath.stat().st_size:
        print("No improvement: empty patch")
        return 1
    identical = filepath.read_bytes() == best.read_bytes()
    if timing_control and not identical:
        raise CheckError("the timing control requires the active incumbent patch")
    started = monotonic()
    deadline = started + timeout_seconds(problem)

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
        if timing_control:
            variants = {"current_best": changes}
        elif not old_best:
            incumbent = changes if identical else patched_files(source, best, spec["paths"], work)
            if same_implementation(changes, incumbent):
                print("No improvement: same implementation as the current best")
                return 1
            variants["current_best"] = incumbent
        variants["submission"] = changes
        image = None if native else ensure_image(remaining())
        installations = prepare_installations(source, problem, work, image, variants, remaining)
        try:
            samples, orders, hashes = measure(problem, installations, work, image, remaining)
        except OutputMismatch as exc:
            print(f"Output differs: {exc}")
            return 1
        if timing_control:
            accepted, wins = timing_decision(samples, "current_best")
            receipt = {"samples_ns": samples, "orders": orders, "paired_wins": wins,
                       "block_sha256": hashes, "elapsed_seconds": round(monotonic() - started, 2)}
            prefix = "Timing control improved" if accepted else "No improvement: not strictly better"
            print(prefix + " · " + json.dumps(receipt))
            return 0 if accepted else 1
        test_results = {
            label: benchmark(problem, installation, work / f"tests-{label}", image, remaining())
            for label, installation in installations.items()
        }

    tests = test_results["pinned"]
    expected_suites = {"upstream", "regression"} if (problem / "regression.py").is_file() else {"upstream"}
    if set(tests) != expected_suites or any(t["exit"] or t["count"] <= 0 or t["skipped"] for t in tests.values()):
        raise CheckError(f"pinned tests failed or were incomplete: {tests}")
    if any(result != tests for result in test_results.values()):
        raise CheckError("a patched variant failed or did not run the same tests as the pin")

    comparator = "pinned" if old_best else "current_best"
    faster, wins = timing_decision(samples, comparator)
    receipt = {
        "value": speedup_value(samples), "samples_ns": samples, "orders": orders,
        "comparator": comparator, "paired_wins": wins, "tests": tests,
        "block_sha256": hashes, "elapsed_seconds": round(monotonic() - started, 2),
    }
    if not faster:
        print("No improvement: not strictly better · " + json.dumps(receipt))
        return 1
    print(json.dumps(receipt))
    return 0


def main(problem):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    comparison = parser.add_mutually_exclusive_group()
    comparison.add_argument("--baseline", action="store_true", help="compare the control to the unchanged pin")
    comparison.add_argument("--timing-control", action="store_true", help="compare the incumbent to itself")
    args = parser.parse_args()
    try:
        return verify(problem, args.file.resolve(), args.baseline, os.environ.get("OPEN_PROBLEMS_NATIVE") == "1",
                      timing_control=args.timing_control)
    except (CheckError, OSError, subprocess.TimeoutExpired, ValueError, SyntaxError, TokenError) as exc:
        print(f"Invalid or unchecked patch: {exc}")
        return 2
