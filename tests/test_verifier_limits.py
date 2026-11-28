import json
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import ci


def run_fixture(tmp_path, program):
    (tmp_path / "verify.py").write_text(program)
    certificate = tmp_path / "candidate.json"
    certificate.write_text("{}")
    return ci.check_file(tmp_path, certificate, record={})


@pytest.mark.skipif(sys.platform != "linux", reason="hosted Linux address-space limit")
def test_math_child_observes_address_space_limit(tmp_path):
    code, out, err = run_fixture(tmp_path, """
import json, resource
print(json.dumps(resource.getrlimit(resource.RLIMIT_AS)))
""")
    assert code == 0, err
    soft, hard = json.loads(out)
    assert 0 < soft <= hard <= ci.MATH_ADDRESS_SPACE


def test_allocation_failure_refuses_certificate(tmp_path):
    result = run_fixture(tmp_path, "raise MemoryError\n")
    assert result == (2, "Invalid or unchecked certificate: verifier ran out of memory", "")
    with pytest.raises(ci.Refused, match="verifier ran out of memory"):
        ci.accepted(result)


def test_output_budget_on_both_pipes(tmp_path, monkeypatch):
    from process_output import bounded_output
    monkeypatch.setattr(ci, "bounded_output", lambda p, t: bounded_output(p, t, limit=8))
    program = "import sys\nsys.stdout.write('1234')\nsys.stderr.write('5678')"
    assert run_fixture(tmp_path, program) == (0, "1234", "5678")
    with pytest.raises(ci.Refused, match="verifier output exceeds 8 bytes"):
        run_fixture(tmp_path, program + "\nsys.stdout.write('9')")


def test_expired_deadline_cannot_return_a_value(tmp_path, monkeypatch):
    from process_output import bounded_output
    monkeypatch.setattr(ci, "bounded_output", lambda p, t: bounded_output(p, 0))
    with pytest.raises(ci.Refused, match="verifier stopped before finishing"):
        run_fixture(tmp_path, 'print(\'{"value":"ordinary receipt"}\')')


def test_deadline_rechecked_after_wait(tmp_path, monkeypatch):
    import process_output
    import subprocess

    elapsed = 0
    wait = subprocess.Popen.wait

    def observe_exit(process, *args, **kwargs):
        nonlocal elapsed
        status = wait(process, *args, **kwargs)
        elapsed = 61
        return status

    monkeypatch.setattr(process_output, "monotonic", lambda: elapsed)
    monkeypatch.setattr(subprocess.Popen, "wait", observe_exit)
    with pytest.raises(ci.Refused, match=r"verifier stopped before finishing \(60s limit\)"):
        run_fixture(tmp_path, 'print(\'{"value":"ordinary receipt"}\')')


FAMILIES = json.loads((Path(__file__).parent / "fixtures/equivalent-witnesses.json").read_text())


@pytest.mark.parametrize("case", FAMILIES, ids=lambda case: case["problem"])
def test_family_cannot_pass_after_deadline(case, monkeypatch):
    from process_output import bounded_output
    problem = ci.ROOT / "problems" / case["problem"]
    record = json.loads((problem / "best/record.json").read_text())
    witness = (problem / "best" / record["active"] if record["active"] else
               problem / "controls/synthetic-worse.json")
    monkeypatch.setattr(ci, "bounded_output", lambda p, t: bounded_output(p, 0))
    with pytest.raises(ci.Refused, match="verifier stopped before finishing"):
        ci.check_file(problem, witness, baseline=True, record=record)
