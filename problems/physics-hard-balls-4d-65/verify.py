"""Verify Hard 4-balls · 65 in a unit 4-ball using only exact arithmetic."""

POINTS = 65
DIMENSION = 4
CUBE = False

from itertools import combinations
from math import isqrt

# Certificates use the exact decimal grid with this many units per unit length.
SCALE = 10**24


def score(doc):
    require(type(doc) is dict and set(doc) == {"centres"}, "expected centres")
    centres = doc["centres"]
    require(type(centres) is list and len(centres) == POINTS, "wrong number of centres")
    for centre in centres:
        require(type(centre) is list and len(centre) == DIMENSION, "wrong dimension")
        require(all(type(x) is int and abs(x) <= SCALE for x in centre), "expected bounded integers")
    require(len({tuple(c) for c in centres}) == POINTS, "coincident centres")
    if CUBE:
        wall = min(min(coordinate, SCALE - coordinate) for centre in centres for coordinate in centre)
    else:
        maximum_square = max(sum(coordinate * coordinate for coordinate in centre) for centre in centres)
        norm_ceiling = isqrt(maximum_square)
        norm_ceiling += norm_ceiling * norm_ceiling != maximum_square
        wall = SCALE - norm_ceiling
    require(wall > 0, "centre outside the open container")
    nearest_square = min(sum((x - y) ** 2 for x, y in zip(a, b))
                         for a, b in combinations(centres, 2))
    radius = min(wall, isqrt(nearest_square) // 2)
    require(radius > 0, "zero certified radius on the coordinate grid")
    return radius


def better(candidate, incumbent):
    return candidate > incumbent


def display(radius):
    whole, fraction = divmod(radius, SCALE)
    return f"r ≥ {whole}.{fraction:024d}"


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
            incumbent = score(read(ROOT / "best" / record["active"]))
            if not better(candidate, incumbent):
                print("No improvement: the certificate is not strictly better")
                return 1
        print(json.dumps({"value": display(candidate)}, ensure_ascii=False))
        return 0
    except (OSError, ValueError, ArithmeticError, RecursionError) as exc:
        print(f"Invalid certificate: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
