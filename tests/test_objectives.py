from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from objectives import compare_bound


def test_maximize_radius_with_exact_decimal_comparison():
    threshold = "0.123456789012345678"
    record = {"value": f"r ≥ {threshold}", "objective": {"sense": "max", "threshold": threshold}}
    assert compare_bound(record, "r ≥ 0.123456789012345679") == 1
    assert compare_bound(record, "r ≥ 0.1234567890123456780") == 0
    assert compare_bound(record, "r ≥ 0.123456789012345677") == -1


def test_minimize_energy_with_equivalent_rational_and_decimal():
    record = {"value": "E ≤ 0.125", "objective": {"sense": "min", "threshold": "1/8"}}
    assert compare_bound(record, "0.125") == 0
    assert compare_bound(record, "E ≤ 1/9") == 1
    assert compare_bound(record, "E ≤ 1/7") == -1


def test_reject_stale_threshold_and_wrong_bound_direction():
    record = {"value": "7", "objective": {"sense": "max", "threshold": "8"}}
    with pytest.raises(ValueError, match="disagrees"):
        compare_bound(record, "9")
    record["objective"]["threshold"] = "7"
    with pytest.raises(ValueError, match="wrong direction"):
        compare_bound(record, "r ≤ 9")


@pytest.mark.parametrize("malformed", [0.125, "1/0", "1/2 trailing", "NaN"])
def test_reject_non_exact_receipts(malformed):
    record = {"value": "1", "objective": {"sense": "min", "threshold": "1"}}
    with pytest.raises(ValueError):
        compare_bound(record, malformed)


@pytest.mark.parametrize(("value", "reason"), [
    ("area ≥ 1", "different objective"),
    ("r > 1", "numeric certified bound"),
    ("r ≥ 1e309", "numeric certified bound"),
    ("r ≥ 1_000", "numeric certified bound"),
    ("r ≥ ０", "numeric certified bound"),
])
def test_bound_must_describe_the_same_exact_quantity(value, reason):
    record = {"value": "r ≥ 0", "objective": {"sense": "max", "threshold": "-0"}}
    with pytest.raises(ValueError, match=reason):
        compare_bound(record, value)


def test_outward_rounding():
    lower = {"value": "r ≥ 1/2", "objective": {"sense": "max", "threshold": "0.5"}}
    assert compare_bound(lower, "r ≥ 0.500000000000000000 (rounded down)") == 0
    upper = {"value": "E ≤ 1/2", "objective": {"sense": "min", "threshold": "0.5"}}
    with pytest.raises(ValueError, match="rounding down"):
        compare_bound(upper, "E ≤ 0.49 (rounded down)")


def test_active_sunflower_comparison_preserves_sub_display_improvement():
    # Both roots fit the same 15-place bin after the 52nd root is taken.
    import runpy
    verifier = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                                  "problems/c49-sunflower/verify.py"))
    count = 10**8
    old = verifier["root"]([count - 1, count, count, count + 1])
    new = verifier["root"]([count] * 4)
    assert verifier["compare"](new, old) == 1
    assert verifier["lower_decimal"](old) == verifier["lower_decimal"](new)


@pytest.mark.parametrize("source", sorted((Path(__file__).parent / "fixtures/withheld").glob("*.json")),
                         ids=lambda p: p.stem)
def test_published_lower_bound_at_scoring_precision(source):
    import json
    from fractions import Fraction

    reference = json.loads(source.read_text())
    path = Path(__file__).resolve().parents[1] / "problems" / source.stem / "best/record.json"
    record = json.loads(path.read_text())
    # Once a submitted witness replaces the seed its bound may be stronger.
    scale = 10**reference["places"]
    raw = Fraction(reference["published_lower"]) * scale
    seed = Fraction(raw.numerator // raw.denominator, scale)
    assert compare_bound(record, str(seed)) <= 0
    if record.get("certificate") == "withheld":
        assert compare_bound(record, str(seed)) == 0
        assert compare_bound(record, str(seed + Fraction(1, scale))) == 1
    assert compare_bound(record, reference["old_headline"]) < 0
