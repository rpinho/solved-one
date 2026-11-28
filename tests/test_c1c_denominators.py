"""Check the existing C1c denominator budgets with an independent small oracle."""
from itertools import combinations_with_replacement
from pathlib import Path
import runpy

import pytest


bounded_lcm = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                                 "problems/c1c-barnard-steinerberger/verify.py"))["bounded_lcm"]


def test_denominator_limits_against_divisibility():
    for values in combinations_with_replacement(range(1, 9), 3):
        expected = next(n for n in range(1, 8**3 + 1) if all(n % d == 0 for d in values))
        bits = expected.bit_length()
        assert bounded_lcm(values, bits, "over budget") == expected
        with pytest.raises(ValueError, match="over budget"):
            bounded_lcm(values, bits - 1, "over budget")


def test_over_budget_stops_consuming_denominators():
    def denominators():
        yield 3
        yield 5
        pytest.fail("read another denominator after exceeding the limit")

    with pytest.raises(ValueError, match="over budget"):
        bounded_lcm(denominators(), 3, "over budget")
