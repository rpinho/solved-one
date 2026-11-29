"""Read one GitHub PR submission and publish the trusted verifier's decision."""
import argparse
import base64
from dataclasses import dataclass
from hashlib import sha1, sha256
import json
import os
from pathlib import Path
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen

from ci import (COMMIT, MAX_BYTES, ROOT, Refused, check_submission, git, submission_problem,
                validate_content)
from promote import record_updates

CONTEXT = "solved-one / verify"
ONE_FILE = "a pull request must add exactly one file and change nothing else"
NEEDS_UPDATE = "update the submission branch to the current base"
PASS = "Passed. The certificate improved or settled the problem."
FAIL = "Rejected or unchecked. See the verification step."
RECORD_FIELDS = ("value", "key", "port_counts", "settled")


class GitHub:
    def __init__(self, server, repo, token):
        self.server = server.rstrip("/")
        self.repo = repo
        self.token = token

    def request(self, method, path, body=None):
        request = Request(f"{self.server}/{path}", method=method,
                          data=None if body is None else json.dumps(body).encode(),
                          headers={"Accept": "application/vnd.github+json",
                                   "Content-Type": "application/json"})
        request.add_unredirected_header("Authorization", f"Bearer {self.token}")
        try:
            with urlopen(request, timeout=20) as response:
                return json.load(response)
        except HTTPError as exc:
            raise Refused(f"GitHub {method} {path.split('?')[0]} returned HTTP {exc.code}") from exc
        except URLError as exc:
            raise Refused(f"GitHub {method} {path.split('?')[0]} was unavailable") from exc

    def get(self, path):
        return self.request("GET", f"repos/{self.repo}/{path}")

    def head(self, branch):
        return self.get(f"git/ref/heads/{quote(branch, safe='/')}")["object"]["sha"]

    def status(self, head, ok, url):
        self.request("POST", f"repos/{self.repo}/statuses/{head}", {
            "context": CONTEXT, "state": "success" if ok else "failure",
            "description": PASS if ok else FAIL, "target_url": url,
        })

    def squash(self, number, head):
        result = self.request("PUT", f"repos/{self.repo}/pulls/{number}/merge", {
            "sha": head, "merge_method": "squash",
        })
        if not result.get("merged"):
            raise Refused("GitHub did not squash the verified head")
        return commit_id(result["sha"])

    def record(self, branch, parent, submission, destination, updates, run_url):
        additions = [{"path": str(path.relative_to(ROOT)),
                      "contents": base64.b64encode(content).decode("ascii")}
                     for path, content in {**updates, destination: submission.content}.items()]
        result = self.request("POST", "graphql", {
            "query": """mutation Record($input: CreateCommitOnBranchInput!) {
                createCommitOnBranch(input: $input) { commit { oid } }
            }""",
            "variables": {"input": {
                "branch": {"repositoryNameWithOwner": self.repo, "branchName": branch},
                "expectedHeadOid": parent,
                "message": {"headline": f"Record verified submission from PR #{submission.number}",
                            "body": f"Verification-run: {run_url.rsplit('/', 1)[-1]}"},
                "fileChanges": {"additions": additions, "deletions": [{"path": submission.path}]},
            }},
        })
        if result.get("errors"):
            raise Refused("GitHub declined the guarded record write: "
                          + ", ".join(item["message"] for item in result["errors"]))
        return commit_id(result["data"]["createCommitOnBranch"]["commit"]["oid"])


@dataclass(frozen=True)
class PullHead:
    number: int
    sha: str
    repo_id: int


@dataclass(frozen=True)
class Submission:
    number: int
    path: str
    blob: str
    content: bytes

    @property
    def digest(self):
        return sha256(self.content).hexdigest()


def commit_id(value):
    if not isinstance(value, str) or not COMMIT.fullmatch(value):
        raise Refused("expected a full Git object ID")
    return value


def pull_head(pr):
    return PullHead(pr["number"], commit_id(pr["head"]["sha"]), pr["head"]["repo"]["id"])


def live_pull(api, head, repo_id, branch, *, allow_merged=False):
    pr = api.get(f"pulls/{head.number}")
    if (not pr["head"].get("repo") or pull_head(pr) != head
            or pr["base"]["repo"]["id"] != repo_id or pr["base"]["ref"] != branch):
        raise Refused("the pull request head, source repository or target changed")
    if pr["state"] != "open" and not (allow_merged and pr.get("merged")):
        raise Refused("the pull request is no longer open")
    return pr


def resolve_run(api, run, repo_id, branch):
    """Find the live PR even when GitHub leaves workflow_run.pull_requests empty."""
    source = run.get("head_repository")
    if not source or not run.get("head_branch"):
        raise Refused("the completed run has no live source repository or branch")
    sha = commit_id(run["head_sha"])
    ref = run["head_branch"]
    query = urlencode({"state": "open", "base": branch,
                       "head": f"{source['owner']['login']}:{ref}", "per_page": 100})
    matches = []
    page = 1
    while True:
        pulls = api.get(f"pulls?{query}&page={page}")
        matches.extend(pull_head(pr) for pr in pulls
                       if pr["head"].get("repo") and pr["head"]["repo"]["id"] == source["id"]
                       and pr["head"]["ref"] == ref and pr["head"]["sha"] == sha
                       and pr["base"]["repo"]["id"] == repo_id and pr["base"]["ref"] == branch)
        if len(pulls) < 100:
            break
        page += 1
    if len(matches) != 1:
        raise Refused("no unique open pull request matches the completed run's exact head")
    return matches[0]


def file_entry(api, commit, path):
    """Walk the exact commit tree through the base repo to a single plain blob."""
    tree = api.get(f"git/commits/{commit}")["tree"]["sha"]
    parts = path.split("/")
    for index, part in enumerate(parts):
        mode, kind = ("100644", "blob") if index == len(parts) - 1 else ("040000", "tree")
        response = api.get(f"git/trees/{commit_id(tree)}")
        entries = [entry for entry in response["tree"] if entry["path"] == part]
        if (response.get("truncated") or len(entries) != 1
                or entries[0]["mode"] != mode or entries[0]["type"] != kind):
            raise Refused("submission must be a regular non-executable file in the recorded tree")
        entry = entries[0]
        tree = entry["sha"]
    return entry


def read_submission(api, head, repo_id, branch, base, *, allow_merged=False, require_ready=False):
    pr = live_pull(api, head, repo_id, branch, allow_merged=allow_merged)
    if require_ready and pr.get("draft"):
        raise Refused("draft submission must be marked ready for review")
    if not pr.get("merged") and (pr["base"]["sha"] != base or api.head(branch) != base):
        raise Refused(NEEDS_UPDATE)
    if pr["changed_files"] != 1:
        raise Refused(ONE_FILE)
    files = api.get(f"pulls/{head.number}/files?per_page=2")
    if len(files) != 1 or files[0]["status"] != "added":
        raise Refused(ONE_FILE)
    changed = files[0]
    path = changed["filename"]
    problem = submission_problem(path, pr["user"]["login"], base)
    comparison = api.get(f"compare/{base}...{head.sha}?per_page=1")
    if comparison["merge_base_commit"]["sha"] != base:
        raise Refused(NEEDS_UPDATE)
    exact_files = comparison["files"]
    if len(exact_files) != 1 or exact_files[0]["status"] != "added":
        raise Refused(ONE_FILE)
    if (exact_files[0]["filename"], exact_files[0]["sha"]) != (path, changed["sha"]):
        raise Refused("the PR file list disagrees with the exact commit comparison")
    entry = file_entry(api, head.sha, path)
    blob = commit_id(entry["sha"])
    if blob != changed["sha"]:
        raise Refused("the PR file list disagrees with the recorded head")
    if not 0 <= entry["size"] <= MAX_BYTES:
        raise Refused("submission exceeds 2 MB")
    response = api.get(f"git/blobs/{blob}")
    if response["encoding"] != "base64" or response["size"] != entry["size"]:
        raise Refused("the Git blob response disagrees with the recorded tree")
    content = base64.b64decode("".join(response["content"].split()), validate=True)
    oid = sha1(f"blob {len(content)}\0".encode() + content, usedforsecurity=False).hexdigest()
    if len(content) != entry["size"] or oid != blob:
        raise Refused("the Git blob bytes disagree with the recorded tree")
    validate_content(content)
    live_pull(api, head, repo_id, branch, allow_merged=allow_merged)
    return problem, Submission(head.number, path, blob, content)


def verify(api, run, repo_id, branch, base):
    head = resolve_run(api, run, repo_id, branch)
    receipt = {"number": head.number, "sha": head.sha, "repo_id": head.repo_id, "base": base}
    try:
        problem, submission = read_submission(api, head, repo_id, branch, base, require_ready=True)
        value = check_submission(problem, submission.path, submission.content)
    except (Refused, OSError, ValueError) as exc:
        # Quote messages on one line so input-derived text cannot become a runner command.
        print(f"REJECTED: {str(exc)!a}", flush=True)
        return {**receipt, "value": None}
    print(f"PASS {submission.path}: {value['value']!a}", flush=True)
    return {**receipt, "path": submission.path, "digest": submission.digest,
            "value": {key: value[key] for key in RECORD_FIELDS if key in value}}


def publish(api, receipt, repo_id, branch, base, url):
    if receipt["base"] != base:
        raise Refused("the write job checkout differs from the verified base")
    head = PullHead(receipt["number"], commit_id(receipt["sha"]), receipt["repo_id"])
    pr = live_pull(api, head, repo_id, branch, allow_merged=True)
    if receipt["value"] is None:
        if pr["state"] == "open":
            if pr["base"]["sha"] != base or api.head(branch) != base:
                raise Refused(NEEDS_UPDATE)
            api.status(head.sha, False, url)
            print(f"{CONTEXT}: failure — {FAIL}", flush=True)
        return

    _, submission = read_submission(api, head, repo_id, branch, base, allow_merged=bool(pr.get("merged")))
    if (submission.path, submission.digest) != (receipt["path"], receipt["digest"]):
        raise Refused("the submission differs from the trusted verifier's receipt")
    destination, updates = record_updates(submission.path, receipt["value"], pr.get("body"))
    already_merged = bool(pr.get("merged"))
    if already_merged:
        # A failed write job can be rerun after its squash has already landed.
        merged = commit_id(pr["merge_commit_sha"])
    else:
        if api.head(branch) != base:
            raise Refused(NEEDS_UPDATE)
        if live_pull(api, head, repo_id, branch).get("draft"):
            print("Draft submission is waiting to be marked ready for review.", flush=True)
            return
        api.status(head.sha, True, url)
        print(f"{CONTEXT}: success — {PASS}", flush=True)
        merged = api.squash(head.number, head.sha)

    pr = live_pull(api, head, repo_id, branch, allow_merged=True)
    commit = api.get(f"git/commits/{merged}")
    if (not pr.get("merged") or pr["merge_commit_sha"] != merged
            or [parent["sha"] for parent in commit["parents"]] != [base]
            or api.head(branch) != merged):
        if not already_merged:
            api.status(head.sha, False, url)
        raise Refused("the base moved during or after the squash; the record was not written")
    entry = file_entry(api, merged, submission.path)
    if entry["sha"] != submission.blob:
        if not already_merged:
            api.status(head.sha, False, url)
        raise Refused("the squash does not contain the verified submission bytes")
    commit = api.record(branch, merged, submission, destination,
                        {path: text.encode() for path, text in updates.items()}, url)
    print(f"Recorded {submission.path} in {commit}", flush=True)
    return commit


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("intake", "verify", "publish"))
    args = parser.parse_args()
    try:
        event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
        repo = event["repository"]
        branch = repo["default_branch"]
        token = os.environ.pop("SOLVED_ONE_TOKEN")
        api = GitHub(os.environ["GITHUB_API_URL"], os.environ["GITHUB_REPOSITORY"], token)
        base = commit_id(git(ROOT, "rev-parse", "HEAD").decode().strip())
        if args.mode == "intake":
            head = pull_head(event["pull_request"])
            _, submission = read_submission(api, head, repo["id"], branch, base)
            print(f"Checked submission format for {submission.path}")
        elif args.mode == "verify":
            receipt = verify(api, event["workflow_run"], repo["id"], branch, base)
            with open(os.environ["GITHUB_OUTPUT"], "a") as output:
                print("receipt=" + json.dumps(receipt, separators=(",", ":")), file=output)
        else:
            recorded = publish(api, json.loads(os.environ["SOLVED_ONE_RECEIPT"]), repo["id"], branch,
                               base, os.environ["SOLVED_ONE_RUN_URL"])
            if recorded:
                with open(os.environ["GITHUB_OUTPUT"], "a") as output:
                    print("recorded=true", file=output)
    except (Refused, OSError, KeyError, TypeError, ValueError) as exc:
        print(f"REJECTED: {str(exc)!a}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
