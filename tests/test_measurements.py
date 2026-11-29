from hashlib import sha256
import json
from pathlib import Path
from subprocess import CompletedProcess
import sys
from zipfile import ZipFile

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from paired_timing import PAIRS, OutputMismatch, collect, speedup_value, timing_decision
from patch_check import CheckError, parse_tests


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


@pytest.mark.parametrize(("reported_duration", "reported_digest"), [
    (1, sha256(b"result bytes").hexdigest()),
    (500, "0" * 64),
])
def test_container_stdout_cannot_set_timing_or_digest(tmp_path, monkeypatch, reported_duration, reported_digest):
    import patch_check

    work = tmp_path / "sample"

    def run(args, image, timeout, binds, *, seed):
        assert args[-1] == "/outputs.zip"
        assert f"type=bind,src={work / 'outputs.zip'},dst=/outputs.zip" in binds
        with ZipFile(work / "outputs.zip", "w") as output:
            output.writestr("result", b"result bytes")
        stdout = json.dumps({"ns": reported_duration, "hashes": {"result": reported_digest}})
        return CompletedProcess(args, 0, stdout.encode(), b""), 500

    monkeypatch.setattr(patch_check, "run", run)
    duration, hashes = patch_check.benchmark(tmp_path, (tmp_path, None), work, "image", 15, seed=b"0" * 16)
    assert duration == 500
    assert hashes == {"result": sha256(b"result bytes").hexdigest()}


def test_host_clock_starts_at_seed_release_and_ends_after_worker_exit(tmp_path, monkeypatch):
    import patch_check

    ready = tmp_path / "ready"
    finished = tmp_path / "finished"
    runtime = tmp_path / "runtime.py"
    runtime.write_text(r"""
from pathlib import Path
import sys
ready, finished = map(Path, sys.argv[-2:])
ready.touch()
sys.stdout.buffer.write(b"\x01")
sys.stdout.buffer.flush()
seed = sys.stdin.buffer.read()
assert len(seed) == 16
finished.write_bytes(seed)
print('{"ns": 1}')
""")
    monkeypatch.setattr(patch_check, "RUNTIME", runtime)
    ticks = iter([100, 600])

    def clock():
        assert ready.exists()
        tick = next(ticks)
        assert finished.exists() == (tick == 600)
        return tick

    monkeypatch.setattr(patch_check, "monotonic_ns", clock)
    seed = bytes(range(16))
    result, duration = patch_check.run([str(ready), str(finished)], None, 15, seed=seed)
    assert duration == 500
    assert finished.read_bytes() == seed
    assert result.stdout == b'{"ns": 1}\n'


@pytest.mark.parametrize(("script", "error"), [
    ("pass", "missing benchmark timing"),
    ("print('premature stdout', flush=True)", "invalid benchmark readiness signal"),
])
def test_sample_requires_readiness(tmp_path, monkeypatch, script, error):
    import patch_check

    runtime = tmp_path / "runtime.py"
    runtime.write_text(script)
    monkeypatch.setattr(patch_check, "RUNTIME", runtime)
    with pytest.raises(CheckError, match=error):
        patch_check.run([], None, 15, seed=bytes(16))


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
