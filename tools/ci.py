"""Check one added submission in a Git diff, or replay the seed controls."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import sys
import tempfile

from patch_check import positive_patch

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / ".open-problems-work"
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


def check_file(problem, file, *, baseline=False, native=False):
    timeout = 540 if (problem / "source.json").exists() else 60
    env = os.environ.copy()
    env.pop("OPEN_PROBLEMS_NATIVE", None)
    if native:
        env["OPEN_PROBLEMS_NATIVE"] = "1"
    command = [sys.executable, "-I", "-B", str(problem / "verify.py")]
    if baseline:
        command.append("--baseline")
    command.append(str(file.resolve()))
    with subprocess.Popen(
        command, cwd=ROOT, env=env, stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, start_new_session=True,
    ) as process:
        try:
            out, err = process.communicate(timeout=timeout)
        except (subprocess.TimeoutExpired, KeyboardInterrupt) as exc:
            os.killpg(process.pid, signal.SIGINT)
            try:
                process.communicate(timeout=15)
            except subprocess.TimeoutExpired:
                os.killpg(process.pid, signal.SIGKILL)
                process.communicate()
            if isinstance(exc, KeyboardInterrupt):
                raise
            raise Refused(f"verifier stopped before finishing ({timeout}s limit)") from exc
    return process.returncode, out.strip(), err.strip()


def validate_file(file):
    if file.is_symlink() or not file.is_file() or file.stat().st_size > 2_000_000:
        raise Refused("expected a regular submission of at most 2 MB")
    data = file.read_bytes()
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


def check_pr(base, head, author):
    if git(ROOT, "rev-parse", "HEAD").decode().strip() != base or git(ROOT, "status", "--porcelain"):
        raise Refused("run PR checks from a clean checkout of the trusted base")
    path = diff_submission(ROOT, base, head)
    problem, _ = problem_info(path, author)
    if (problem / "best" / Path(path).name).exists():
        raise Refused("that submission number has already been used")
    if git(ROOT, "ls-tree", "-r", "-z", base, "--", f"submissions/{problem.name}/"):
        raise Refused("a merged submission for this problem is waiting to be recorded")
    if int(git(ROOT, "cat-file", "-s", f"{head}:{path}")) > 2_000_000:
        raise Refused("submission exceeds 2 MB")
    with tempfile.TemporaryDirectory(prefix="submission-", dir=WORK) as temp:
        file = Path(temp) / Path(path).name
        file.write_bytes(git(ROOT, "show", f"{head}:{path}"))
        validate_file(file)
        receipt = accepted(check_file(problem, file))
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


def run_controls(native):
    failures = []
    for problem in sorted((ROOT / "problems").iterdir()):
        cases = json.loads((problem / "controls" / "cases.json").read_text())
        record = json.loads((problem / "best" / "record.json").read_text())
        with tempfile.TemporaryDirectory(prefix="control-", dir=WORK) as temp:
            work = Path(temp)
            active = problem / "best" / record["active"]
            copy = work / active.name
            shutil.copyfile(active, copy)
            baselines = [("baseline", active, 0, True, "")]
            cases = baselines + [("duplicate", copy, 1, False, "No improvement")] + [
                (name, problem / "controls" / file, code, baseline, match)
                for name, file, code, baseline, match in cases
            ]
            if (problem / "source.json").is_file() and not active.stat().st_size:
                public = work / "public-control.patch"
                try:
                    positive_patch(problem, json.loads((problem / "source.json").read_text()), public)
                    cases.append(("public positive", public, 0, False, "Passing patch"))
                except Exception as exc:
                    failures.append(f"{problem.name}/public positive")
                    print(f"FAIL {problem.name} / public positive · {exc}", flush=True)
            for name, file, expected, baseline, contains in cases:
                try:
                    validate_file(file)
                    code, out, err = check_file(problem, file, baseline=baseline, native=native)
                    passed = code == expected and contains in out
                    if code == 0:
                        accepted((code, out, err))
                    print(f"{'PASS' if passed else 'FAIL'} {problem.name} / {name}"
                          f" · exit {code} · {out}", flush=True)
                    if not passed and err:
                        print(err, file=sys.stderr, flush=True)
                except (Refused, OSError) as exc:
                    passed = False
                    print(f"FAIL {problem.name} / {name} · {exc}", flush=True)
                if not passed:
                    failures.append(f"{problem.name}/{name}")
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
            run_controls(getattr(args, "native_controls", False))
    except (Refused, OSError, subprocess.TimeoutExpired, ValueError) as exc:
        print(f"REJECTED: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
