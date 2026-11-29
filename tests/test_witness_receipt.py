import json
from itertools import combinations
import runpy
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import ci


def test_baseline_reports_the_fact_proved_by_the_strong_edge_colouring_fixture():
    problem = ci.ROOT / "problems/erdos-149-strong-edge-colouring"
    witness = problem / "best/certificate.json"
    data = json.loads(witness.read_text())
    n = data["n"]
    edges = {frozenset(edge) for edge in data["edges"]}
    maximum_degree = max(sum(vertex in edge for edge in edges) for vertex in range(n))
    # Every pair of edges conflicts, so each edge needs its own colour.
    for first, second in combinations(edges, 2):
        assert first & second or any(frozenset((u, v)) in edges for u in first for v in second)
    assert (maximum_degree, len(edges)) == (4, 20)
    settles, detail = runpy.run_path(str(problem / "verify.py"))["evaluate"](data)
    assert not settles and detail == "maximum degree 4, strong chromatic index 20"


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
