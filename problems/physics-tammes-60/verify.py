"""Certify the largest pairwise cosine of an exact spherical code."""
import argparse
from fractions import Fraction
from itertools import combinations
import json
from math import isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parent
N = 60
DIMENSION = 3
COORD_LIMIT = 10**36
SCORE_SCALE = 10**12


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def read(path):
    if not path.is_file() or path.stat().st_size > 2_000_000:
        raise ValueError("expected a JSON file of at most 2 MB")
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)


def greater(dot, norm_product, best_dot, best_norm_product):
    # Compare the signs first. Squaring reverses order on the negative half.
    if (dot < 0) != (best_dot < 0):
        return dot >= 0
    left = dot * dot * best_norm_product
    right = best_dot * best_dot * norm_product
    return left < right if dot < 0 else left > right


def score(certificate):
    if type(certificate) is not dict or certificate.keys() != {"directions"}:
        raise ValueError("expected only the directions field")
    directions = certificate["directions"]
    if type(directions) is not list or len(directions) != N:
        raise ValueError(f"expected {N} directions")
    with_norms = []
    for point in directions:
        if type(point) is not list or len(point) != DIMENSION:
            raise ValueError(f"expected {DIMENSION} coordinates per direction")
        if any(type(value) is not int or abs(value) > COORD_LIMIT for value in point):
            raise ValueError("coordinates must be bounded integers")
        norm_squared = sum(value * value for value in point)
        if norm_squared == 0:
            raise ValueError("zero direction")
        with_norms.append((point, norm_squared))

    # Each vector represents its positive radial normalization. The cosine
    # is dot/sqrt(norm_product). This also handles non-unit input exactly.
    best_dot, best_norm_product = -1, 1
    for (point, norm), (other, other_norm) in combinations(with_norms, 2):
        dot = sum(a * b for a, b in zip(point, other))
        norm_product = norm * other_norm
        if dot > 0 and dot * dot == norm_product:
            raise ValueError("coincident normalized directions")
        if greater(dot, norm_product, best_dot, best_norm_product):
            best_dot, best_norm_product = dot, norm_product

    numerator = (best_dot * SCORE_SCALE)**2
    floor = isqrt(numerator // best_norm_product)
    if best_dot < 0:
        return -floor
    return floor + (floor * floor * best_norm_product < numerator)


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
                incumbent = Fraction(record["objective"]["threshold"]) * SCORE_SCALE
            else:
                incumbent = score(read(ROOT / "best" / record["active"]))
            if candidate >= incumbent:
                print("No improvement: the certified cosine did not decrease")
                return 1
        whole, fraction = divmod(abs(candidate), SCORE_SCALE)
        minus = "-" if candidate < 0 else ""
        print(json.dumps({"value": f"max cosine ≤ {minus}{whole}.{fraction:012d}"}, ensure_ascii=False))
        return 0
    except (ValueError, OSError, ArithmeticError, RecursionError) as exc:
        print(f"Invalid certificate: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
