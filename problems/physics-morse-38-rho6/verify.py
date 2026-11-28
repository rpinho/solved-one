"""Certify the total Morse energy of a free cluster."""
import argparse
from decimal import Context, Decimal, localcontext
from fractions import Fraction
from itertools import combinations
import json
from math import isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parent
N = 38
RHO = 6
INTERVAL_DIGITS = 28
INTERVAL_SCALE = 10**INTERVAL_DIGITS
SCORE_SCALE = 10**6
STEP = INTERVAL_SCALE // SCORE_SCALE


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "duplicate JSON key")
        result[key] = value
    return result


def read(path):
    require(path.is_file() and path.stat().st_size <= 2_000_000, "expected a file of at most 2 MB")
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)


def exp_endpoint(argument, upper):
    """Round exp(argument / INTERVAL_SCALE) outward on the fixed-point grid."""
    # e > 2 and 2**100 > INTERVAL_SCALE, so 0 <= exp(x) < 1 / INTERVAL_SCALE
    # for x below -100. The tail also keeps huge separations in decimal range.
    if argument < -100 * INTERVAL_SCALE:
        return int(upper)
    value = Decimal(argument).scaleb(-INTERVAL_DIGITS).exp()
    # Decimal.exp is correctly rounded. Its adjacent values bracket the exact exp.
    endpoint = value.next_plus() if upper else value.next_minus()
    numerator, denominator = endpoint.as_integer_ratio()
    quotient, remainder = divmod(numerator * INTERVAL_SCALE, denominator)
    return quotient + (upper and bool(remainder))


def score(doc):
    require(type(doc) is dict and doc.keys() == {"scale", "positions"}, "expected scale and positions")
    scale = doc["scale"]
    require(type(scale) is int and 1 <= scale <= 10**36, "expected a positive bounded integer scale")
    points = doc["positions"]
    require(type(points) is list and len(points) == N, f"expected {N} positions")
    for point in points:
        require(type(point) is list and len(point) == 3, "expected three coordinates per position")
        require(all(type(x) is int and abs(x) < 10**50 for x in point), "expected bounded integer coordinates")

    lower = upper = 0
    denominator = scale**2
    grid = INTERVAL_SCALE
    with localcontext(Context(prec=60)):
        for first, second in combinations(points, 2):
            # Enclose the Euclidean distance by exact integer square root.
            squared = grid**2 * sum((x - y)**2 for x, y in zip(first, second))
            distance_low = isqrt(squared // denominator)
            distance_high = distance_low + (distance_low**2 * denominator != squared)

            # t = exp(rho * (1 - r)). Work with the endpoints of t - 1.
            q_low = exp_endpoint(RHO * (grid - distance_high), False) - grid
            q_high = exp_endpoint(RHO * (grid - distance_low), True) - grid
            squares = (q_low**2, q_high**2)
            term_low = 0 if q_low <= 0 <= q_high else min(squares)
            term_high = max(squares)
            # Pair energy is (t - 1)**2 - 1. Bound each signed term outward.
            lower += term_low // grid - grid
            upper += -(-term_high // grid) - grid
    return lower, upper


def rounded_upper(bounds):
    return -(-bounds[1] // STEP)


def display(bounds):
    units = rounded_upper(bounds)
    whole, fraction = divmod(abs(units), SCORE_SCALE)
    sign = "-" if units < 0 else ""
    return f"E ≤ {sign}{whole}.{fraction:06d}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--baseline", action="store_true")
    args = parser.parse_args()
    try:
        candidate = score(read(args.file))
        if not args.baseline:
            record = read(ROOT / "best" / "record.json")
            if record["active"] is None:
                improves = Fraction(rounded_upper(candidate), SCORE_SCALE) < Fraction(record["objective"]["threshold"])
            else:
                incumbent = score(read(ROOT / "best" / record["active"]))
                improves = (candidate[1] < incumbent[0]
                            and rounded_upper(candidate) < rounded_upper(incumbent))
            if not improves:
                print("No improvement: the certified energy is not strictly lower")
                return 1
        print(json.dumps({"value": display(candidate)}, ensure_ascii=False))
        return 0
    except (OSError, ValueError, ArithmeticError, RecursionError) as exc:
        print(f"Invalid certificate: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
