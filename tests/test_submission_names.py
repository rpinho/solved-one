from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from ci import Refused, problem_info


@pytest.mark.parametrize("name", [
    "README.md", "tools/ci.py", ".github/workflows/check.yml",
    "problems/erdos-142/verify.py", "problems/erdos-142/best/record.json",
    "submissions/../example-1.json", "submissions/erdos-142/nested/example-1.json",
])
def test_only_submission_names_are_valid(name):
    with pytest.raises(Refused, match="expected submissions/"):
        problem_info(name, "example")


def test_handle_and_extension_match_the_submission():
    path = "submissions/erdos-142/example-1.json"
    assert problem_info(path, "Example")[0].name == "erdos-142"
    with pytest.raises(Refused, match="must match the pull request author"):
        problem_info(path, "other")
    with pytest.raises(Refused, match="expected a .json submission"):
        problem_info(path.replace(".json", ".patch"), "example")
