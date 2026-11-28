"""Verify Electrostatics · Thomson problem with 1382 charges using only exact arithmetic."""

POINTS = 1382
DIMENSION = 3
EXPONENT = 1

from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt

# All interval endpoints use this common scale.
SCALE = 10**28


def score(doc):
    require(type(doc) is dict and set(doc) == {"directions"}, "expected directions")
    vectors = doc["directions"]
    require(type(vectors) is list and len(vectors) == POINTS, "wrong number of charges")
    normalized_directions = []
    for vector in vectors:
        require(type(vector) is list and len(vector) == DIMENSION, "wrong dimension")
        require(all(type(x) is int and abs(x) < 10**50 for x in vector), "expected bounded integers")
        divisor = gcd(*vector)
        require(divisor != 0, "zero direction")
        normalized_directions.append(tuple(x // divisor for x in vector))
    require(len(set(normalized_directions)) == POINTS, "coincident charges")
    data = [(v, sum(x * x for x in v)) for v in normalized_directions]

    lower = upper = 0
    # The interaction at squared chord length d is d**(-EXPONENT/2).
    scaled_numerator = SCALE ** (EXPONENT + 2)
    for (x, xx), (y, yy) in combinations(data, 2):
        numerator = SCALE * sum(a * b for a, b in zip(x, y))
        norm_product = xx * yy
        magnitude = isqrt(numerator * numerator // norm_product)
        exact = numerator * numerator == magnitude * magnitude * norm_product
        if numerator >= 0:
            cosine_lower, cosine_upper = magnitude, magnitude + (not exact)
        else:
            cosine_lower, cosine_upper = -magnitude - (not exact), -magnitude
        chord_lower = 2 * (SCALE - cosine_upper)
        chord_upper = 2 * (SCALE - cosine_lower)
        require(chord_lower > 0, "charges too close to enclose at the stated precision")
        lower += isqrt(scaled_numerator // chord_upper ** EXPONENT)
        denominator = chord_lower ** EXPONENT
        term_upper = isqrt(scaled_numerator // denominator)
        upper += term_upper + (term_upper * term_upper * denominator != scaled_numerator)
    return lower, upper


def better(candidate, incumbent):
    return candidate[1] < incumbent[0]


SCORE_SCALE = 10**7
STEP = SCALE // SCORE_SCALE


def rounded_upper(bounds):
    return -(-bounds[1] // STEP)


def display(bounds):
    whole, fraction = divmod(rounded_upper(bounds), SCORE_SCALE)
    return f"E ≤ {whole}.{fraction:07d}"


import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def require(condition, message):
    if not condition:
        raise ValueError(message)


def object_from_pairs(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "duplicate JSON key")
        result[key] = value
    return result


def read(path):
    require(path.is_file() and path.stat().st_size <= 2_000_000, "expected a file of at most 2 MB")
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=object_from_pairs)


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
                upper = Fraction(rounded_upper(candidate), SCORE_SCALE)
                improves = upper < Fraction(record["objective"]["threshold"])
            else:
                incumbent = score(read(ROOT / "best" / record["active"]))
                improves = (better(candidate, incumbent)
                            and rounded_upper(candidate) < rounded_upper(incumbent))
            if not improves:
                print("No improvement: the certificate is not strictly better")
                return 1
        print(json.dumps({"value": display(candidate)}, ensure_ascii=False))
        return 0
    except (OSError, ValueError, ArithmeticError, RecursionError) as exc:
        print(f"Invalid certificate: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
