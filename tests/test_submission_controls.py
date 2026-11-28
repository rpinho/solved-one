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
