"""Certify the total 12–6 Lennard-Jones energy of a free cluster."""
import argparse
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
N = 102
INTERVAL_SCALE = 10**28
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


def score(doc):
    require(type(doc) is dict and doc.keys() == {"scale", "positions"}, "expected scale and positions")
    scale = doc["scale"]
    require(type(scale) is int and 1 <= scale <= 10**36, "expected a positive bounded integer scale")
    points = doc["positions"]
    require(type(points) is list and len(points) == N, f"expected {N} positions")
    for point in points:
        require(type(point) is list and len(point) == 3, "expected three coordinates per position")
        require(all(type(x) is int and abs(x) < 10**50 for x in point), "expected bounded integer coordinates")
    require(len(set(map(tuple, points))) == N, "coincident atoms")

    lower = upper = 0
    scale_sixth = scale**6
    factor = 4 * INTERVAL_SCALE * scale_sixth
    for first, second in combinations(points, 2):
        squared = sum((x - y)**2 for x, y in zip(first, second))
        # If D is the integer squared distance, r^(-6) = scale^6 / D^3.
        # Enclose the signed pair energy by floor and ceiling integer division.
        cube = squared**3
        term_lower, remainder = divmod(factor * (scale_sixth - cube), cube**2)
        lower += term_lower
        upper += term_lower + bool(remainder)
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
