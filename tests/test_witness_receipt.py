import json
from itertools import combinations
import runpy
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import ci


def test_baseline_reports_the_fact_proved_by_the_sparse_half_fixture():
    problem = ci.ROOT / "problems/erdos-128-sparse-half"
    witness = problem / "best/certificate.json"
    data = json.loads(witness.read_text())
    n = data["n"]
    edges = {frozenset(edge) for edge in data["edges"]}
    minimum_half_edges = min(
        sum(frozenset(pair) in edges for pair in combinations(half, 2))
        for half in combinations(range(n), n // 2)
    )
    assert 50 * minimum_half_edges == n * n
    settles, detail = runpy.run_path(str(problem / "verify.py"))["evaluate"](data)
    assert not settles and detail == "minimum half density 1/50"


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
