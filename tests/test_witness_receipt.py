import json
from itertools import combinations
import runpy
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


def test_shadow_receipt_scopes_the_inequality_to_the_finite_family():
    problem = ci.ROOT / "problems/zhao-ge-antichain-shadow"
    data = json.loads((problem / "best/certificate.json").read_text())
    sets = [{v for v in range(data["n"]) if mask >> v & 1} for mask in data["family"]]
    shadow = {part for member in sets for part in combinations(sorted(member), data["d"])}
    assert (len(sets), len(shadow)) == (10, 10)
    settles, fact = runpy.run_path(str(problem / "verify.py"))["evaluate"](data)
    assert not settles and fact == "10 sets, 10 shadow sets; the shadow inequality holds for this family"
