"""Check one added submission in a Git diff, or replay the seed controls."""
import argparse
import json
import math
import os
from pathlib import Path
import re
import resource
import shutil
import signal
import subprocess
import sys
import tempfile

from objectives import compare_bound
from process_output import OutputLimit, bounded_output

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / ".solved-one-work"
MAX_BYTES = 2_000_000
MAX_INTEGER_DIGITS = sys.int_info.default_max_str_digits
MATH_ADDRESS_SPACE = 4 * 1024**3
COMMIT = re.compile(r"[0-9a-f]{40}")
LOGIN = r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?"
SUBMISSION = re.compile(
    rf"submissions/(?P<slug>[a-z0-9]+(?:-[a-z0-9]+)*)/(?P<login>{LOGIN})-"
    r"(?P<serial>[1-9][0-9]{0,14})\.(?P<extension>json|patch)"
)


class Refused(Exception):
    pass


def git(repo, *args):
    result = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, timeout=30)
    if result.returncode:
        raise Refused(f"git {args[0]} failed")
    return result.stdout


def problem_info(path, author=None):
    match = SUBMISSION.fullmatch(path)
    if not match:
        raise Refused("expected submissions/<slug>/<github-handle>-<n>.<ext>")
    slug, login, _, extension = match.groups()
    if "--" in login or (author is not None and login.lower() != author.lower()):
        raise Refused("submission handle must match the pull request author")
    problem = ROOT / "problems" / slug
    if not (problem / "verify.py").is_file():
        raise Refused("unknown problem")
    record = json.loads((problem / "best" / "record.json").read_text())
    if extension != record["extension"]:
        raise Refused(f"expected a .{record['extension']} submission")
    return problem, record


def diff_submission(repo, base, head):
    if not COMMIT.fullmatch(base) or not COMMIT.fullmatch(head):
        raise Refused("base and head must be full commit IDs")
    try:
        git(repo, "merge-base", "--is-ancestor", base, head)
    except Refused as exc:
        raise Refused("update the submission branch to the current base") from exc
    raw = git(repo, "diff", "--no-ext-diff", "--no-renames", "--name-status", "-z", base, head)
    fields = raw.split(b"\0")
    if len(fields) != 3 or fields[0] != b"A":
        raise Refused("a pull request must add exactly one file and change nothing else")
    try:
        path = fields[1].decode("ascii")
    except UnicodeError as exc:
        raise Refused("submission path must use ASCII") from exc
    if not SUBMISSION.fullmatch(path):
        raise Refused("added file is outside the submission path format")
    info = git(repo, "ls-tree", "-z", head, "--", path)
    header, _, name = info.partition(b"\t")
    if not header.startswith(b"100644 blob ") or name != fields[1] + b"\0":
        raise Refused("submission must be a regular non-executable file")
    return path


def limit_math_memory():
    soft, hard = resource.getrlimit(resource.RLIMIT_AS)
    cap = min(bound for bound in (MATH_ADDRESS_SPACE, soft, hard) if bound != resource.RLIM_INFINITY)
    resource.setrlimit(resource.RLIMIT_AS, (cap, cap))


def check_file(problem, file, *, baseline=False, native=False, record=None, trusted_control=False,
               timing_control=False):
    if file.suffix == ".json":
        try:
            with file.open("rb") as source:
                data = source.read(MAX_BYTES + 1)
            validate_content(data)
            validate_json(data)
        except Refused as exc:
            return 2, f"Invalid certificate: {exc}", ""
    if record is None:
        record = json.loads((problem / "best" / "record.json").read_text())
    withheld = record.get("certificate") == "withheld"
    if withheld and record["active"] is not None:
        raise Refused("a withheld record must have a null active certificate")
    # Exact math fixtures can exceed a submission's deadline on a shared host.
    timeout = 120 if trusted_control else 60
    software = (problem / "source.json").exists()
    if software:
        from patch_check import timeout_seconds

        timeout = timeout_seconds(problem) + 35
    env = os.environ.copy()
    env.pop("OPEN_PROBLEMS_NATIVE", None)
    if native:
        env["OPEN_PROBLEMS_NATIVE"] = "1"
    command = [sys.executable, "-I", "-B", str(problem / "verify.py")]
    if timing_control:
        command.append("--timing-control")
    elif baseline or withheld:
        command.append("--baseline")
    command.append(str(file.resolve()))
    with subprocess.Popen(
        command, cwd=ROOT, env=env, stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, start_new_session=True,
        preexec_fn=limit_math_memory if sys.platform == "linux" and not software else None,
    ) as process:
        try:
            stdout, stderr = bounded_output(process, timeout)
        except (OutputLimit, subprocess.TimeoutExpired, KeyboardInterrupt) as exc:
            # Give the Docker supervisor a chance to remove its named container.
            if software:
                try:
                    os.killpg(process.pid, signal.SIGINT)
                    process.wait(timeout=15)
                except (ProcessLookupError, subprocess.TimeoutExpired):
                    pass
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            process.wait()
            if isinstance(exc, KeyboardInterrupt):
                raise
            if isinstance(exc, OutputLimit):
                raise Refused(str(exc)) from exc
            raise Refused(f"verifier stopped before finishing ({timeout}s limit)") from exc
    out = stdout.decode("utf-8", errors="replace")
    err = stderr.decode("utf-8", errors="replace")
    if not software and process.returncode and err.strip().splitlines()[-1:] == ["MemoryError"]:
        return 2, "Invalid or unchecked certificate: verifier ran out of memory", ""
    result = process.returncode, out.strip(), err.strip()
    if withheld and not baseline and process.returncode == 0:
        value = accepted(result)["value"]
        if compare_bound(record, value) <= 0:
            return 1, "No improvement: not strictly better", ""
    return result


def validate_file(file):
    if file.is_symlink() or not file.is_file() or file.stat().st_size > MAX_BYTES:
        raise Refused("expected a regular submission of at most 2 MB")
    validate_content(file.read_bytes())


def validate_json(data):
    def unique_keys(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise Refused("duplicate JSON key")
            result[key] = value
        return result

    def finite(token):
        if not math.isfinite(float(token)):
            raise Refused("JSON number must be finite")
        # Each verifier still parses numbers according to its own exact schema.

    def integer(token):
        if len(token) - token.startswith("-") > MAX_INTEGER_DIGITS:
            raise Refused(f"JSON integer exceeds {MAX_INTEGER_DIGITS} digits")
        # This pass validates structure. The verifier parses its own exact values.

    def check_depth(value, depth):
        if isinstance(value, (dict, list)):
            if depth > 64:
                raise Refused("JSON nesting exceeds 64")
            for item in value.values() if isinstance(value, dict) else value:
                check_depth(item, depth + 1)

    try:
        value = json.loads(data.decode("utf-8"), object_pairs_hook=unique_keys,
                           parse_float=finite, parse_constant=finite, parse_int=integer)
        check_depth(value, 1)
    except RecursionError as exc:
        raise Refused("JSON nesting exceeds 64") from exc
    except ValueError as exc:
        raise Refused("malformed JSON") from exc


def validate_content(data):
    if len(data) > MAX_BYTES:
        raise Refused("submission exceeds 2 MB")
    try:
        data.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise Refused("submission must be UTF-8") from exc
    if b"\0" in data:
        raise Refused("submission must be a text file")


def accepted(result):
    status, output, error = result
    if status != 0:
        raise Refused(error or output or f"checker exited {status}")
    try:
        receipt = json.loads(output)
        if type(receipt["value"]) is not str:
            raise ValueError
    except (ValueError, KeyError, TypeError) as exc:
        raise Refused("checker did not return a value") from exc
    return receipt


PAUSED = {
    "perceval-probabilities": (
        "Perceval records are paused: on the hosted runner the current best measures below the 1.05x margin "
        "against the pin because import and setup dominate each sample (see CHANGELOG.md)"
    ),
}


def submission_problem(path, author, base):
    problem, _ = problem_info(path, author)
    if problem.name in PAUSED:
        raise Refused(PAUSED[problem.name])
    if (problem / "best" / Path(path).name).exists():
        raise Refused("that submission number has already been used")
    if git(ROOT, "ls-tree", "-r", "-z", base, "--", f"submissions/{problem.name}/"):
        raise Refused("a merged submission for this problem is waiting to be recorded")
    return problem


def check_submission(problem, path, content):
    validate_content(content)
    WORK.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="submission-", dir=WORK) as temp:
        file = Path(temp) / Path(path).name
        file.write_bytes(content)
        return accepted(check_file(problem, file))


def check_pr(base, head, author):
    if git(ROOT, "rev-parse", "HEAD").decode().strip() != base or git(ROOT, "status", "--porcelain"):
        raise Refused("run PR checks from a clean checkout of the trusted base")
    path = diff_submission(ROOT, base, head)
    problem = submission_problem(path, author, base)
    if int(git(ROOT, "cat-file", "-s", f"{head}:{path}")) > MAX_BYTES:
        raise Refused("submission exceeds 2 MB")
    receipt = check_submission(problem, path, git(ROOT, "show", f"{head}:{path}"))
    print(f"PASS {path} · {receipt['value']}")


def control_diff(work):
    repo = work / "fake-pr"
    git(work, "init", "-q", str(repo))

    def commit(message):
        git(repo, "add", ".")
        git(repo, "-c", "user.name=CI fixtures", "-c", "user.email=fixtures@example.invalid",
            "-c", "commit.gpgsign=false",
            "commit", "-qm", message)
        return git(repo, "rev-parse", "HEAD").decode().strip()

    (repo / "README.md").write_text("trusted\n")
    base = commit("trusted base")
    path = "submissions/erdos-142/example-1.json"
    file = repo / path
    file.parent.mkdir(parents=True)
    file.write_text("{}\n")
    head = commit("one submission")
    if diff_submission(repo, base, head) != path:
        raise Refused("one-file diff was not recognised")
    (repo / "README.md").write_text("extra edit\n")
    head = commit("extra path")
    try:
        diff_submission(repo, base, head)
    except Refused as exc:
        if "exactly one file" not in str(exc):
            raise
        print("PASS fake PR adds a submission and touches a second path → rejected", flush=True)
    else:
        raise Refused("fake PR touching a second path was accepted")


def run_controls(native, *, math_only=False, slug=None):
    failures = []
    problems = sorted((ROOT / "problems").iterdir())
    if slug:
        problems = [problem for problem in problems if problem.name == slug]
        if not problems:
            raise Refused("unknown control target")
    for problem in problems:
        if math_only and (problem / "source.json").is_file():
            continue
        cases = json.loads((problem / "controls" / "cases.json").read_text())
        record = json.loads((problem / "best" / "record.json").read_text())
        with tempfile.TemporaryDirectory(prefix="control-", dir=WORK) as temp:
            work = Path(temp)
            withheld = record.get("certificate") == "withheld"
            if withheld:
                worse = problem / "controls" / "synthetic-worse.json"
                primary = [
                    ("synthetic worse is valid", worse, 0, True, ""),
                    ("synthetic worse", worse, 1, False, "No improvement"),
                ]
            else:
                active = problem / "best" / record["active"]
                copy = work / active.name
                shutil.copyfile(active, copy)
                software = (problem / "source.json").is_file()
                label = "current best against unchanged pin" if software else "baseline"
                refusal = "No improvement: same implementation as the current best" if software else "No improvement"
                primary = [(label, active, 0, True, ""), ("duplicate", copy, 1, False, refusal)]
                if problem.name in PAUSED:
                    print(f"SKIP {problem.name} / {label} · {PAUSED[problem.name]}", flush=True)
                    primary = primary[1:]
                if software:
                    from cosmetic_controls import cosmetic_cases

                    primary.extend(cosmetic_cases(problem, active, work))
            cases = primary + [
                (name, problem / "controls" / file, code, baseline, match)
                for name, file, code, baseline, match in cases
            ]
            for name, file, expected, baseline, contains in cases:
                try:
                    validate_file(file)
                    code, out, err = check_file(
                        problem, file, baseline=baseline, native=native, record=record, trusted_control=True,
                    )
                    passed = code == expected and contains in out
                    if code == 0:
                        receipt = accepted((code, out, err))
                        if "checked" in receipt:
                            passed = passed and receipt["value"] == receipt["checked"]
                        if withheld and name == "synthetic worse is valid":
                            passed = passed and compare_bound(record, receipt["value"]) < 0
                    print(f"{'PASS' if passed else 'FAIL'} {problem.name} / {name}"
                          f" · exit {code} · {out}", flush=True)
                    if not passed and err:
                        print(err, file=sys.stderr, flush=True)
                except (Refused, OSError, ValueError) as exc:
                    passed = False
                    print(f"FAIL {problem.name} / {name} · {exc}", flush=True)
                if not passed:
                    failures.append(f"{problem.name}/{name}")
            if problem.name in {"perceval-probabilities", "pybedtools-bam-count", "skbio-msa"}:
                try:
                    code, out, err = check_file(problem, active, native=native, timing_control=True,
                                                record=record, trusted_control=True)
                    passed = code == 1 and out.startswith("No improvement: not strictly better · ")
                    print(f"{'PASS' if passed else 'FAIL'} {problem.name} / identical-code timing"
                          f" · exit {code} · {out}", flush=True)
                    if not passed and err:
                        print(err, file=sys.stderr, flush=True)
                except (Refused, OSError, ValueError) as exc:
                    passed = False
                    print(f"FAIL {problem.name} / identical-code timing · {exc}", flush=True)
                if not passed:
                    failures.append(f"{problem.name}/identical-code timing")
    with tempfile.TemporaryDirectory(prefix="fake-pr-", dir=WORK) as temp:
        try:
            control_diff(Path(temp))
        except Refused as exc:
            failures.append("fake PR")
            print(f"FAIL fake PR · {exc}", flush=True)
    if failures:
        raise Refused("controls failed: " + ", ".join(failures))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="mode")
    controls = sub.add_parser("controls")
    controls.add_argument("--native-controls", action="store_true")
    selection = controls.add_mutually_exclusive_group()
    selection.add_argument("--math", action="store_true", help="run all non-software controls")
    selection.add_argument("--problem", help="run controls for one problem")
    pr = sub.add_parser("pr")
    pr.add_argument("--base", required=True)
    pr.add_argument("--head", required=True)
    pr.add_argument("--author", required=True)
    candidate = sub.add_parser("candidate")
    candidate.add_argument("slug")
    candidate.add_argument("file", type=Path)
    args = parser.parse_args()
    WORK.mkdir(exist_ok=True)
    try:
        if args.mode == "pr":
            check_pr(args.base, args.head, args.author)
        elif args.mode == "candidate":
            extension = args.file.suffix.removeprefix(".")
            problem, _ = problem_info(f"submissions/{args.slug}/local-1.{extension}")
            validate_file(args.file)
            print(accepted(check_file(problem, args.file))["value"])
        else:
            run_controls(getattr(args, "native_controls", False),
                         math_only=getattr(args, "math", False), slug=getattr(args, "problem", None))
    except (Refused, OSError, subprocess.TimeoutExpired, ValueError) as exc:
        print(f"REJECTED: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
