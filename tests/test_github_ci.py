"""Exercise GitHub's fork metadata with a token scoped to the base repository."""
import base64
from copy import deepcopy
from hashlib import sha1
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import github_ci as ci

REPO = "owner/solved-one"
FORK = "contributor/private-fork"
HEAD = "1" * 40
MERGED = "2" * 40
LATER = "3" * 40
RECORDED = "4" * 40
BASE = ci.git(ci.ROOT, "rev-parse", "HEAD").decode().strip()
PATH = "submissions/erdos-142/contributor-1.json"
CONTENT = (ci.ROOT / "problems/erdos-142/best/r5-117.json").read_bytes()
BLOB = sha1(f"blob {len(CONTENT)}\0".encode() + CONTENT, usedforsecurity=False).hexdigest()
RUN_URL = "https://github.com/owner/solved-one/actions/runs/100"
RUN = {
    "head_branch": "witness/first", "head_sha": HEAD,
    "head_repository": {"id": 42, "full_name": FORK, "owner": {"login": "contributor"}},
    "pull_requests": [],
}


class GitHubFixture(ci.GitHub):
    def __init__(self):
        super().__init__("https://api.github.example", REPO, "fixture")
        self.pr = {
            "number": 7, "state": "open", "merged": False, "changed_files": 1,
            "user": {"login": "contributor"},
            "head": {"sha": HEAD, "ref": RUN["head_branch"], "repo": {"id": 42, "full_name": FORK}},
            "base": {"sha": BASE, "ref": "main", "repo": {"id": 17, "full_name": REPO}},
        }
        self.file = {"filename": PATH, "status": "added", "sha": BLOB}
        self.files = [self.file]
        self.exact_files = [self.file]
        self.branch_head = BASE
        self.merge_base = BASE
        self.squash_parent = BASE
        self.squash_blob = BLOB
        self.mode = "100644"
        self.raw_content = CONTENT
        self.extra_pulls = []
        self.calls = []
        self.writes = []
        self.move_before_record = False

    def request(self, method, path, body=None):
        self.calls.append((method, path))
        if path == "graphql":
            assert method == "POST"
            variables = body["variables"]["input"]
            self.writes.append(("record", variables))
            if self.move_before_record:
                self.branch_head = LATER
            if variables["expectedHeadOid"] != self.branch_head:
                return {"errors": [{"message": "expectedHeadOid differs"}]}
            self.branch_head = RECORDED
            return {"data": {"createCommitOnBranch": {"commit": {"oid": RECORDED}}}}
        prefix = f"repos/{REPO}/"
        assert path.startswith(prefix), f"the base installation token denied {path}"
        suffix = path.removeprefix(prefix)
        if method == "POST" and suffix == f"statuses/{HEAD}":
            self.writes.append(("status", body))
            return {}
        if method == "PUT" and suffix == "pulls/7/merge":
            assert body == {"sha": HEAD, "merge_method": "squash"}
            self.writes.append(("squash", body))
            self.pr.update(state="closed", merged=True, merge_commit_sha=MERGED)
            self.branch_head = MERGED
            return {"merged": True, "sha": MERGED}
        assert method == "GET"
        if suffix.startswith("pulls?"):
            query = parse_qs(urlsplit(suffix).query)
            owner = self.pr["head"]["repo"]["full_name"].split("/")[0]
            assert query["head"] == [f"{owner}:{self.pr['head']['ref']}"]
            assert query["base"] == ["main"]
            return deepcopy([self.pr, *self.extra_pulls])
        if suffix == "pulls/7":
            return deepcopy(self.pr)
        if suffix == "pulls/7/files?per_page=2":
            return deepcopy(self.files)
        if suffix == "git/ref/heads/main":
            return {"object": {"sha": self.branch_head}}
        if suffix == f"compare/{BASE}...{HEAD}?per_page=1":
            return {"merge_base_commit": {"sha": self.merge_base}, "files": deepcopy(self.exact_files)}
        if suffix == f"git/commits/{MERGED}":
            return {"tree": {"sha": "8" * 40}, "parents": [{"sha": self.squash_parent}]}
        if suffix == f"git/commits/{HEAD}":
            return {"tree": {"sha": "5" * 40}, "parents": [{"sha": BASE}]}
        entries = {
            "5" * 40: {"path": "submissions", "mode": "040000", "type": "tree", "sha": "6" * 40},
            "6" * 40: {"path": "erdos-142", "mode": "040000", "type": "tree", "sha": "7" * 40},
            "7" * 40: {"path": "contributor-1.json", "mode": self.mode, "type": "blob",
                       "sha": BLOB, "size": len(CONTENT)},
        }
        for original, merged_tree, child in [("5", "8", "9" * 40),
                                              ("6", "9", "a" * 40),
                                              ("7", "a", self.squash_blob)]:
            entries[merged_tree * 40] = {**entries[original * 40], "sha": child}
        if suffix.startswith("git/trees/"):
            return {"tree": [entries[suffix.removeprefix("git/trees/")]], "truncated": False}
        if suffix == f"git/blobs/{BLOB}":
            return {"size": len(CONTENT), "encoding": "base64",
                    "content": base64.encodebytes(self.raw_content).decode()}
        raise AssertionError(f"unexpected request: {method} {suffix}")


class ForkCI(unittest.TestCase):
    def setUp(self):
        self.api = GitHubFixture()
        self.head = ci.PullHead(7, HEAD, 42)

    def verify(self):
        return ci.verify(self.api, RUN, 17, "main", BASE)

    def publish(self, receipt):
        ci.publish(self.api, receipt, 17, "main", BASE, RUN_URL)

    def accepted_receipt(self):
        # Exercise the writer with known bytes and a synthetic decision. This claims no record.
        with patch.object(ci, "check_submission", return_value={"value": "Synthetic test result",
                                                               "key": "test-row"}):
            return self.verify()

    def test_fork_head_and_single_blob_access_use_only_base_api(self):
        similar = deepcopy(self.api.pr)
        similar["head"]["repo"]["id"] = 99
        self.api.extra_pulls.append(similar)
        result = self.verify()
        self.assertEqual(result["repo_id"], 42)
        self.assertIsNone(result["value"])
        self.assertIn(("GET", f"repos/{REPO}/git/commits/{HEAD}"), self.api.calls)
        self.assertEqual([path for _, path in self.api.calls if "/git/blobs/" in path],
                         [f"repos/{REPO}/git/blobs/{BLOB}"])
        self.assertEqual(self.api.writes, [])

    def test_no_improvement_posts_failure_without_writes_to_main(self):
        with patch("builtins.print") as log:
            receipt = self.verify()
        self.assertIn("No improvement: r_5(117) already has lower bound 68", str(log.call_args))
        self.publish(receipt)
        self.assertEqual(self.api.writes, [("status", {"context": "solved-one / verify",
                         "state": "failure", "description": ci.FAIL, "target_url": RUN_URL})])

    def test_two_files_rejected_before_fetching_any_blob(self):
        self.api.pr["changed_files"] = 2
        self.api.files.append({"filename": "extra-file.txt", "status": "added"})
        with patch("builtins.print") as log:
            receipt = self.verify()
        self.assertIn(ci.ONE_FILE, str(log.call_args))
        self.publish(receipt)
        self.assertEqual([kind for kind, _ in self.api.writes], ["status"])
        self.assertFalse(any("/git/blobs/" in path for _, path in self.api.calls))

    def test_exact_comparison_rejects_stale_pr_file_list(self):
        self.api.exact_files = [self.api.file, {"filename": "extra-file.txt", "status": "added"}]
        with self.assertRaisesRegex(ci.Refused, "exactly one file"):
            ci.read_submission(self.api, self.head, 17, "main", BASE)

    def test_old_base_rejected(self):
        self.api.merge_base = LATER
        with self.assertRaisesRegex(ci.Refused, ci.NEEDS_UPDATE):
            ci.read_submission(self.api, self.head, 17, "main", BASE)

    def test_nonregular_blob_rejected(self):
        for mode in ("120000", "100755"):
            with self.subTest(mode=mode):
                self.api.mode = mode
                with self.assertRaisesRegex(ci.Refused, "regular non-executable"):
                    ci.read_submission(self.api, self.head, 17, "main", BASE)

    def test_git_blob_content_checked_against_oid(self):
        self.api.raw_content = CONTENT[:-1] + b" "
        with self.assertRaisesRegex(ci.Refused, "blob bytes disagree"):
            ci.read_submission(self.api, self.head, 17, "main", BASE)

    def test_ambiguous_head_is_rejected(self):
        another = deepcopy(self.api.pr)
        another["number"] = 8
        self.api.extra_pulls.append(another)
        with self.assertRaisesRegex(ci.Refused, "no unique open pull request"):
            self.verify()

    def test_changed_head_is_never_published(self):
        receipt = self.accepted_receipt()
        self.api.pr["head"]["sha"] = LATER
        with self.assertRaisesRegex(ci.Refused, "head, source repository or target changed"):
            self.publish(receipt)
        self.assertEqual(self.api.writes, [])

    def test_accepted_head_squashed_and_recorded_with_branch_guard(self):
        self.publish(self.accepted_receipt())
        self.assertEqual([kind for kind, _ in self.api.writes], ["status", "squash", "record"])
        status = self.api.writes[0][1]
        self.assertEqual((status["context"], status["state"], status["description"]),
                         ("solved-one / verify", "success", ci.PASS))
        record = self.api.writes[-1][1]
        self.assertEqual(record["message"]["body"], "Verification-run: 100")
        self.assertEqual(record["expectedHeadOid"], MERGED)
        self.assertEqual(record["branch"], {"repositoryNameWithOwner": REPO, "branchName": "main"})
        changes = record["fileChanges"]
        self.assertEqual(changes["deletions"], [{"path": PATH}])
        written = {file["path"]: base64.b64decode(file["contents"]) for file in changes["additions"]}
        self.assertEqual(written["problems/erdos-142/best/contributor-1.json"], CONTENT)
        self.assertEqual(json.loads(written["problems/erdos-142/best/record.json"])["active"],
                         "contributor-1.json")
        self.assertIn(b"| @contributor |", written["README.md"])
        self.assertIn(b"best/contributor-1.json", written["problems/erdos-142/PROBLEM.md"])

    def test_optional_credit_comes_from_live_pr_in_publish(self):
        receipt = self.accepted_receipt()
        self.api.pr["body"] = "Agent: Example CLI (v2)+/-_1.0\r\nModel: " + "M" * 60
        self.publish(receipt)
        additions = self.api.writes[-1][1]["fileChanges"]["additions"]
        entry = next(item for item in additions if item["path"].endswith("/record.json"))
        record = json.loads(base64.b64decode(entry["contents"]))
        self.assertEqual(record["agent"], "Example CLI (v2)+/-_1.0")
        self.assertEqual(record["model"], "M" * 60)
        self.assertIs(record["agent_model_self_reported"], True)

    def test_bad_credit_does_not_reject_a_record_or_inherit_old_credit(self):
        import promote
        problem, old = promote.problem_info(PATH)
        old.update(agent="Old CLI", model="Old model", agent_model_self_reported=True)
        for body in (None, "Agent: " + "x" * 61, "Model: M☃", "Agent: A\tB", "Model: <text>"):
            with self.subTest(body=body), patch.object(promote, "problem_info",
                                                       return_value=(problem, deepcopy(old))):
                _, updates = promote.record_updates(PATH, {"value": "synthetic"}, body)
                record = json.loads(updates[problem / "best" / "record.json"])
                self.assertTrue({"model", "agent", "agent_model_self_reported"}.isdisjoint(record))
        self.assertEqual(promote.self_reported_fields("Agent: A\nModel: <invalid>"),
                         {"agent": "A", "agent_model_self_reported": True})

    def test_base_move_before_squash_refuses_all_writes(self):
        receipt = self.accepted_receipt()
        self.api.branch_head = LATER
        with self.assertRaisesRegex(ci.Refused, ci.NEEDS_UPDATE):
            self.publish(receipt)
        self.assertEqual(self.api.writes, [])

    def test_stale_negative_receipt_cannot_replace_a_current_status(self):
        receipt = self.verify()
        self.api.branch_head = LATER
        with self.assertRaisesRegex(ci.Refused, ci.NEEDS_UPDATE):
            self.publish(receipt)
        self.assertEqual(self.api.writes, [])

    def test_draft_is_refused_before_scoring(self):
        self.api.pr["draft"] = True
        with patch("builtins.print") as log:
            receipt = self.verify()
        self.assertIsNone(receipt["value"])
        self.assertIn("draft submission must be marked ready for review", str(log.call_args))
        self.assertFalse(any("/git/blobs/" in path for _, path in self.api.calls))

    def test_draft_is_not_merged(self):
        receipt = self.accepted_receipt()
        self.api.pr["draft"] = True
        self.publish(receipt)
        self.assertEqual(self.api.writes, [])

    def test_squash_onto_different_parent_does_not_write_record(self):
        receipt = self.accepted_receipt()
        self.api.squash_parent = LATER
        with self.assertRaisesRegex(ci.Refused, "base moved during or after the squash"):
            self.publish(receipt)
        self.assertEqual([kind for kind, _ in self.api.writes], ["status", "squash", "status"])
        self.assertEqual(self.api.writes[-1][1]["state"], "failure")

    def test_wrong_squash_blob_withdraws_this_jobs_status(self):
        receipt = self.accepted_receipt()
        self.api.squash_blob = "b" * 40
        with self.assertRaisesRegex(ci.Refused, "squash does not contain the verified submission bytes"):
            self.publish(receipt)
        self.assertEqual([kind for kind, _ in self.api.writes], ["status", "squash", "status"])
        self.assertEqual(self.api.writes[-1][1]["state"], "failure")
        # A later retry did not publish the provisional success and must not post another status.
        with self.assertRaisesRegex(ci.Refused, "squash does not contain the verified submission bytes"):
            self.publish(receipt)
        self.assertEqual(len(self.api.writes), 3)

    def test_server_rejects_record_if_base_moves_and_writer_can_retry(self):
        receipt = self.accepted_receipt()
        self.api.move_before_record = True
        with self.assertRaisesRegex(ci.Refused, "declined the guarded record write"):
            self.publish(receipt)
        self.assertEqual(self.api.branch_head, LATER)
        # A retry is possible when a squash is still the branch tip.
        self.api.branch_head = MERGED
        self.api.move_before_record = False
        self.publish(receipt)
        self.assertEqual([kind for kind, _ in self.api.writes],
                         ["status", "squash", "record", "record"])
        self.assertEqual(self.api.branch_head, RECORDED)


if __name__ == "__main__":
    unittest.main()
