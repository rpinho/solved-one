import json
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import patch_check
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


@pytest.mark.parametrize(("submission_ns", "expected"), [
    (99_999_999, 0),
    (100_000_000, 1),
    (100_000_001, 1),
])
def test_one_nanosecond_at_strict_five_percent_margin(submission_ns, expected, tmp_path, monkeypatch, capsys):
    # Exercise the release decision with two deterministic timer readings.
    problem = patch_check.ROOT / "problems" / "deeptools-bigwig"
    record = json.loads((problem / "best/record.json").read_text())
    patch = problem / "best" / record["active"]
    monkeypatch.setattr(patch_check, "WORK", tmp_path)
    monkeypatch.setattr(patch_check, "upstream", lambda *_: tmp_path)
    monkeypatch.setattr(patch_check, "patched_files", lambda *_: {})
    monkeypatch.setattr(patch_check, "build_pin", lambda *_: None)
    times = iter([105_000_000, submission_ns])

    def measurements(*_):
        result = sample()
        result["tests"]["regression"] = result["tests"]["upstream"].copy()
        result["ns"] = [next(times)] * 5
        return result

    monkeypatch.setattr(patch_check, "benchmark", measurements)
    assert patch_check.verify(problem, patch, old_best=True, native=True) == expected
    output = capsys.readouterr().out
    if expected == 1:
        prefix, _, output = output.partition(" · ")
        assert prefix == "No improvement: not strictly better"
    assert json.loads(output)["value"] == "1.050× speedup over the pin"


@pytest.mark.parametrize("elapsed_ns", [499, 500, 501])
def test_sum_of_samples_fits_in_host_interval(elapsed_ns, tmp_path, monkeypatch):
    from subprocess import CompletedProcess
    problem = patch_check.ROOT / "problems/deeptools-bigwig"
    reading = sample()
    proc = CompletedProcess([], 0, json.dumps(reading).encode(), b"")
    host_clock = iter([1_000, 1_000 + elapsed_ns])
    monkeypatch.setattr(patch_check, "monotonic_ns", lambda: next(host_clock))
    monkeypatch.setattr(patch_check, "run", lambda *args: proc)
    if elapsed_ns < sum(reading["ns"]):
        with pytest.raises(CheckError, match="timed samples exceed the host elapsed time"):
            patch_check.benchmark(problem, tmp_path, tmp_path, None, 60)
    else:
        assert patch_check.benchmark(problem, tmp_path, tmp_path, None, 60) == reading
