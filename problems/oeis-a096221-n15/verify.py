"""Certify an OEIS incumbent or a strictly better finite construction."""

import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations
import json
from math import gcd, lcm
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent


def unique_keys(pairs):
    data = {}
    for key, value in pairs:
        if key in data:
            raise ValueError("duplicate JSON key")
        data[key] = value
    return data


def read(path):
    with path.open("rb") as source:
        data = source.read(2_000_001)
    if len(data) > 2_000_000:
        raise ValueError("certificate exceeds 2 MB")
    return json.loads(data.decode("utf-8"), object_pairs_hook=unique_keys)


def need(ok, message):
    if not ok:
        raise ValueError(message)


def field(data, key):
    need(type(data) is dict and data.keys() == {key}, f"expected only '{key}'")
    items = data[key]
    need(type(items) is list and bool(items), f"'{key}' must be a nonempty array")
    return items


def integers(item, length):
    need(type(item) is list and len(item) == length
         and all(type(x) is int for x in item), f"expected {length} integers")
    return tuple(item)


def points(data, length=2, board=None):
    items = [integers(item, length) for item in field(data, "points")]
    need(len(set(items)) == len(items), "repeated point")
    if board is not None:
        need(all(0 <= x < board for item in items for x in item), "point outside board")
    return items


N = 15
MAXIMIZE = False


def score(data):
    gaps = field(data, "gaps")
    primes = []
    candidate = 2
    while len(primes) < N:
        if all(candidate % p for p in primes if p*p <= candidate):
            primes.append(candidate)
        candidate += 1
    need(all(type(gap) is int and gap > 0 for gap in gaps), "gap must be positive")
    need(sorted(gap for gap in gaps if gap != 1) == primes, "wrong prime gaps")
    marks = [0]
    for gap in gaps:
        marks.append(marks[-1] + gap)
    distances = {b - a for a, b in combinations(marks, 2)}
    need(len(distances) == marks[-1], "missing distance")
    return len(gaps)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--baseline", action="store_true")
    args = parser.parse_args()
    try:
        candidate = score(read(args.file))
        record = read(ROOT / "best" / "record.json")
        if args.baseline:
            need(str(candidate) == record["value"], "incumbent score differs from record")
        else:
            incumbent = score(read(ROOT / "best" / record["active"]))
            better = candidate > incumbent if MAXIMIZE else candidate < incumbent
            if not better:
                print("No improvement: score is not strictly better")
                return 1
        print(json.dumps({"value": str(candidate)}))
        return 0
    except (ValueError, OSError, ArithmeticError, RecursionError) as exc:
        print(f"Invalid certificate: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
