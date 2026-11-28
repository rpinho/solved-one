import json
from math import lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import ci


def test_baseline_reports_the_fact_proved_by_the_odd_cover_fixture():
    problem = ci.ROOT / "problems/erdos-7-odd-cover"
    witness = problem / "best/certificate.json"
    classes = json.loads(witness.read_text())["classes"]
    period = lcm(*(modulus for _, modulus in classes))
    assert any(all(x % modulus != residue for residue, modulus in classes) for x in range(period))
    receipt = ci.accepted(ci.check_file(problem, witness, baseline=True))
    assert receipt["value"] == receipt["checked"] == "an uncovered residue exists"
