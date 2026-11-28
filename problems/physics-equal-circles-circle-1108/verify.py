"""Certify a packing radius from integer coordinates."""
import argparse
from itertools import combinations
import json
from math import isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parent
N = 1108
DIMENSION = 2
ROUND_CONTAINER = True
CONTAINER_RADIUS = 1000000000000000000000000000000000000
GRID = 10**36
PLACES = 18
STEP = GRID // 10**PLACES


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


def score(certificate):
    if type(certificate) is not dict or certificate.keys() != {"centres"}:
        raise ValueError("expected only the centres field")
    centres = certificate["centres"]
    if type(centres) is not list or len(centres) != N:
        raise ValueError(f"expected {N} centres")
    for point in centres:
        if type(point) is not list or len(point) != DIMENSION:
            raise ValueError(f"expected {DIMENSION} coordinates per centre")
        if any(type(value) is not int or abs(value) > GRID for value in point):
            raise ValueError("coordinates must be bounded integers")

    if ROUND_CONTAINER:
        furthest_squared = max(sum(value * value for value in point) for point in centres)
        # ceil(sqrt(x)) = 1 + floor(sqrt(x-1)) for positive integer x.
        wall_limit = CONTAINER_RADIUS - (1 + isqrt(furthest_squared - 1) if furthest_squared else 0)
    else:
        furthest = max(abs(value) for point in centres for value in point)
        wall_limit = CONTAINER_RADIUS - furthest
    if wall_limit <= 0:
        raise ValueError("centre is on or outside the container wall")

    nearest_squared = min(
        sum((a - b)**2 for a, b in zip(point, other))
        for point, other in combinations(centres, 2)
    )
    if nearest_squared == 0:
        raise ValueError("coincident centres")
    # A positive radius r is feasible precisely when every wall clearance
    # is at least r and every pair is separated by at least 2r.
    radius = min(wall_limit, isqrt(nearest_squared) // 2) // STEP
    if radius == 0:
        raise ValueError("no positive radius at scoring precision")
    return radius


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--baseline", action="store_true")
    args = parser.parse_args()
    try:
        candidate = score(read(args.file))
        if not args.baseline:
            record = read(ROOT / "best" / "record.json")
            incumbent = score(read(ROOT / "best" / record["active"]))
            if candidate <= incumbent:
                print("No improvement: the certified radius did not increase")
                return 1
        value = f"r ≥ {candidate // 10**PLACES}.{candidate % 10**PLACES:0{PLACES}d}"
        print(json.dumps({"value": value}, ensure_ascii=False))
        return 0
    except (ValueError, OSError, ArithmeticError, RecursionError) as exc:
        print(f"Invalid certificate: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
