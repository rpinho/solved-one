import json
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from patch_check import CheckError, parse_measurements


def sample():
    return {"ns": [100] * 5, "hashes": [{"result": "a" * 64}] * 6,
            "tests": {"upstream": {"exit": 0, "count": 1, "skipped": 0}}}


def test_measurements_preserve_real_test_failures():
    data = sample()
    data["tests"]["upstream"]["exit"] = 1
    assert parse_measurements(json.dumps(data)) == data


@pytest.mark.parametrize(("field", "bad", "reason"), [
    ("ns", [1, 2, 3, 4, True], "timing samples"),
    ("hashes", [{"result": "short"}] * 6, "output digests"),
    ("tests", {}, "test measurements"),
    ("tests", {"upstream": {"count": True, "exit": 0, "skipped": 0}}, "test measurements"),
    ("tests", {"upstream": {"count": 1, "exit": 0}}, "test measurements"),
    ("tests", {"upstream": {"count": 1, "exit": 0, "skipped": -1}}, "test measurements"),
])
def test_invalid_measurement(field, bad, reason):
    data = sample()
    data[field] = bad
    with pytest.raises(CheckError, match=reason):
        parse_measurements(json.dumps(data))
