import json
from itertools import combinations
import runpy
from math import lcm
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import ci


def test_baseline_reports_the_fact_proved_by_the_odd_cover_fixture():
    problem = ci.ROOT / "problems/erdos-7-odd-cover"
    witness = problem / "best/certificate.json"
    classes = json.loads(witness.read_text())["classes"]
    period = lcm(*(modulus for _, modulus in classes))
    assert any(all(x % modulus != residue for residue, modulus in classes) for x in range(period))
    settles, detail = runpy.run_path(str(problem / "verify.py"))["evaluate"](json.loads(witness.read_text()))
    assert not settles and detail == "an uncovered residue exists"


def test_shadow_receipt_scopes_the_inequality_to_the_finite_family():
    problem = ci.ROOT / "problems/zhao-ge-antichain-shadow"
    data = json.loads((problem / "best/certificate.json").read_text())
    sets = [{v for v in range(data["n"]) if mask >> v & 1} for mask in data["family"]]
    shadow = {part for member in sets for part in combinations(sorted(member), data["d"])}
    assert (len(sets), len(shadow)) == (10, 10)
    settles, fact = runpy.run_path(str(problem / "verify.py"))["evaluate"](data)
    assert not settles and fact == "10 sets, 10 shadow sets; the shadow inequality holds for this family"


@pytest.mark.parametrize("slug", json.loads(
    (Path(__file__).parent / "fixtures/finite-witness-problems.json").read_text()
))
def test_receipt_reports_the_witness_evaluation(slug):
    problem = ci.ROOT / "problems" / slug
    record = json.loads((problem / "best/record.json").read_text())
    witness = problem / "best" / record["active"]
    evaluate = runpy.run_path(str(problem / "verify.py"))["evaluate"]
    _, fact = evaluate(json.loads(witness.read_text()))
    receipt = ci.accepted(ci.check_file(problem, witness, baseline=True))
    assert receipt["value"] == receipt["checked"] == fact
