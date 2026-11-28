import json
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from paired_timing import PAIRS, OutputMismatch, collect, speedup_value, timing_decision
from patch_check import CheckError, parse_sample, parse_tests


def test_test_measurements_preserve_real_test_failures():
    failures = {"upstream": {"exit": 1, "count": 1, "skipped": 0}}
    assert parse_tests(json.dumps({"tests": failures})) == failures


@pytest.mark.parametrize("counts", [
    {}, {"count": True, "exit": 0, "skipped": 0}, {"count": 1, "exit": 0},
    {"count": 1, "exit": 0, "skipped": -1}, {"count": 1, "exit": 0, "skipped": 2},
])
def test_invalid_test_measurement(counts):
    with pytest.raises(CheckError, match="invalid test measurements"):
        parse_tests(json.dumps({"tests": {"upstream": counts}}))


@pytest.mark.parametrize(("ns", "hashes", "reason"), [
    (True, {"result": "a" * 64}, "invalid timing sample"),
    (1, {"result": "short"}, "invalid output digests"),
    (501, {"result": "a" * 64}, "timed sample exceeds the host elapsed time"),
])
def test_invalid_sample(ns, hashes, reason):
    with pytest.raises(CheckError, match=reason):
        parse_sample(json.dumps({"ns": ns, "hashes": hashes}), 500)


def test_host_interval_boundary():
    hashes = {"result": "a" * 64}
    assert parse_sample(json.dumps({"ns": 500, "hashes": hashes}), 500) == (500, hashes)


@pytest.mark.parametrize(("submission_ns", "accepted", "wins"), [
    (99_999_999, True, 10), (100_000_000, False, 0), (100_000_001, False, 0),
])
def test_strict_margin_and_ten_of_eleven(submission_ns, accepted, wins):
    samples = {"pinned": [125_000_000] * PAIRS, "submission": [submission_ns] * 10 + [100_000_000]}
    assert timing_decision(samples, "pinned") == (accepted, wins)
    assert speedup_value(samples) == "1.250× speedup over the pin"


def test_incomplete_paired_decision_cannot_pass():
    with pytest.raises(ValueError, match="11 paired timings"):
        timing_decision({"pinned": [200] * 10, "submission": [100] * 10}, "pinned")


def test_seed_and_outputs_are_matched_within_each_pair():
    calls = []

    def sample(label, seed):
        calls.append((label, seed))
        return len(calls), {"seed": seed.hex()}

    samples, orders, hashes = collect(["pinned", "submission"], sample)
    assert len(orders) == len(hashes) == PAIRS + 1
    assert len({seed for _, seed in calls}) == PAIRS + 1
    for index, ((left, seed), (right, copy)) in enumerate(zip(calls[::2], calls[1::2], strict=True)):
        assert seed == copy
        assert orders[index] == [left, right]
        assert {left, right} == samples.keys()
        assert hashes[index] == {"seed": seed.hex()}
    assert all(len(values) == PAIRS for values in samples.values())
    assert min(t for values in samples.values() for t in values) == 3


def test_warmup_output_must_match_even_when_timings_are_discarded():
    with pytest.raises(OutputMismatch, match=r"block 0, submission \(result\)"):
        collect(["pinned", "submission"], lambda label, _: (1, {"result": label}))


def test_native_supervisor_starts_fresh_workers(tmp_path, monkeypatch):
    from hashlib import sha256

    import patch_check

    problem = tmp_path / "example"
    problem.mkdir()
    (problem / "benchmark.py").write_text('''
def prepare(installed, work, seed):
    def sample():
        def call():
            with (work / "sample-marker").open("xb") as marker:
                marker.write(b"one call")
            return {"result": seed.to_bytes(16, "big")}
        return call
    return sample
''')
    monkeypatch.setattr(patch_check, "RUNNER", patch_check.ROOT / "tools/benchmark_suite.py")
    installations = {"pinned": (problem, None), "submission": (problem, None)}
    samples, orders, hashes = patch_check.measure(problem, installations, tmp_path, None, lambda: 15)
    assert all(len(times) == PAIRS for times in samples.values())
    assert len({h["result"] for h in hashes}) == len(orders) == PAIRS + 1
    seed = bytes.fromhex("ba" * 16)
    _, result = patch_check.benchmark(problem, (problem, None), tmp_path / "extra", None, 15, seed=seed)
    assert result == {"result": sha256(seed).hexdigest()}
