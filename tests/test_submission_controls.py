import re

import pytest

from test_github_ci import BASE, FORK, HEAD, PATH, REPO, GitHubFixture, ci


@pytest.fixture(params=[(17, REPO), (42, FORK)], ids=["same-repo", "fork"])
def pull(request):
    repo_id, full_name = request.param
    api = GitHubFixture()
    api.pr["head"]["repo"] = {"id": repo_id, "full_name": full_name}
    return api, ci.PullHead(api.pr["number"], HEAD, repo_id)


@pytest.mark.parametrize("path", [
    ".github/workflows/check.yml", ".github/workflows/verify.yml", "tools/ci.py",
    "problems/erdos-142/verify.py", "problems/erdos-142/best/record.json",
    "problems/erdos-142/controls/cases.json",
])
def test_submission_with_second_path(pull, path):
    api, head = pull
    api.pr["changed_files"] = 2
    api.files.append({"filename": path, "status": "modified"})
    with pytest.raises(ci.Refused, match=re.escape(ci.ONE_FILE)):
        ci.read_submission(api, head, 17, "main", BASE)
    assert api.writes == []
    assert not any("/git/blobs/" in url for _, url in api.calls)


def test_rename_into_submissions(pull):
    api, head = pull
    api.file.update(status="renamed", previous_filename="original.json")
    with pytest.raises(ci.Refused, match=re.escape(ci.ONE_FILE)):
        ci.read_submission(api, head, 17, "main", BASE)


def test_author_and_filename_disagree(pull):
    api, head = pull
    api.pr["user"]["login"] = "another-author"
    with pytest.raises(ci.Refused, match="handle must match the pull request author"):
        ci.read_submission(api, head, 17, "main", BASE)


@pytest.mark.parametrize(("source", "target", "reason"), [
    (21, 22, "No improvement: score is not strictly better"),
    (22, 21, "Invalid certificate: point outside board"),
])
def test_other_board_checked_under_destination_rules(source, target, reason):
    slug = f"oeis-a250000-n{target}"
    path = PATH.replace("erdos-142", slug)
    problem = ci.submission_problem(path, "contributor", BASE)
    origin = ci.ROOT / "problems" / f"oeis-a250000-n{source}"
    content = (origin / "best/certificate.json").read_bytes()
    with pytest.raises(ci.Refused, match=re.escape(reason)):
        ci.check_submission(problem, path, content)


def test_progression_witness_under_strong_edge_colouring_problem():
    content = b'{"k":5,"n":117,"points":[1]}\n'
    target = PATH.replace("erdos-142", "erdos-149-strong-edge-colouring")
    with pytest.raises(ci.Refused, match="expected exactly these keys: n, edges"):
        ci.check_submission(ci.submission_problem(target, "contributor", BASE), target, content)


def test_main_like_branch_receives_its_own_status():
    from copy import deepcopy
    from test_github_ci import RUN, RUN_URL

    api = GitHubFixture()
    ref = "main-sored3-control"
    source_repo = {"id": 17, "full_name": REPO, "owner": {"login": "owner"}}
    api.pr["head"].update(ref=ref, repo=source_repo)
    run = dict(RUN, head_branch=ref, head_repository=source_repo)
    other = deepcopy(api.pr)
    other["head"].update(ref="main", sha=BASE)
    api.extra_pulls.append(other)
    receipt = ci.verify(api, run, 17, "main", BASE)
    assert receipt["sha"] == HEAD and receipt["value"] is None
    ci.publish(api, receipt, 17, "main", BASE, RUN_URL)
    assert [(kind, body["state"]) for kind, body in api.writes] == [("status", "failure")]
    assert api.calls[-1] == ("POST", f"repos/{REPO}/statuses/{HEAD}")


@pytest.mark.parametrize("slug", ["perceval-probabilities", "pybedtools-bam-count", "skbio-msa"])
def test_software_records_enter_verification(slug):
    path = PATH.replace("erdos-142", slug).replace(".json", ".patch")
    assert ci.submission_problem(path, "contributor", BASE).name == slug


def test_paused_problem_refused(monkeypatch):
    from ci import PAUSED

    monkeypatch.setitem(PAUSED, "perceval-probabilities", "paused for testing")
    path = PATH.replace("erdos-142", "perceval-probabilities").replace(".json", ".patch")
    with pytest.raises(ci.Refused, match="paused for testing"):
        ci.submission_problem(path, "contributor", BASE)
