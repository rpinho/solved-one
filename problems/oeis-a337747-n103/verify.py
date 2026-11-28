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


N = 103
MAXIMIZE = True


def ellipse_score(spec):
    # z = exp(2*pi*i*j/m). Substituting (2 Re z, Im z) in a circle
    # equation and multiplying by z**2 gives constant and leading
    # coefficients 3/4. Four distinct unit roots therefore lie on a
    # circle exactly when their product is 1. Conversely the resulting
    # polynomial has conjugate middle coefficients and real z**2 term,
    # so these coefficients give a real circle equation.
    need(type(spec) is dict and spec.keys() == {"modulus", "indices"},
         "expected an ellipse modulus and indices")
    modulus = spec["modulus"]
    sequence = spec["indices"]
    need(type(modulus) is int and modulus > 0, "invalid modulus")
    need(type(sequence) is list and len(sequence) == N
         and all(type(i) is int and 0 <= i < modulus for i in sequence),
         "invalid ellipse indices")
    available = set(sequence)
    need(len(available) == N, "repeated point")
    count = 0
    for i, j, k in combinations(sorted(available), 3):
        fourth = (-i - j - k) % modulus
        count += fourth > k and fourth in available
    return count


def rational_score(data):
    items = field(data, "points")
    need(len(items) == N, f"expected {N} points")
    locations = []
    for item in items:
        need(type(item) is list and len(item) == 2, "expected a coordinate pair")
        pair = []
        for coordinate in item:
            need(type(coordinate) in (int, str), "expected integer or fraction")
            if type(coordinate) is int:
                need(abs(coordinate) < 10**32, "coordinate too large")
            if type(coordinate) is str:
                need(len(coordinate) <= 65, "coordinate fraction too long")
                need(re.fullmatch(r"-?[0-9]+(?:/[1-9][0-9]*)?", coordinate),
                     "expected integer or fraction")
            pair.append(Fraction(coordinate))
        locations.append(tuple(pair))
    need(len(set(locations)) == N, "repeated point")
    # Lift each point to z = x² + y². A nonvertical plane through
    # three lifted points is the equation of their circle.
    circles = Counter()
    lifted = [(x, y, x*x + y*y) for x, y in locations]
    for (x, y, z), (u, v, w), (p, q, t) in combinations(lifted, 3):
        a = (u-x)*(q-y) - (v-y)*(p-x)
        if not a:
            continue
        b = ((v-y)*(t-z) - (w-z)*(q-y)) / a
        c = ((w-z)*(p-x) - (u-x)*(t-z)) / a
        d = -z - b*x - c*y
        circles[b, c, d] += 1
    return sum(triples == 4 for triples in circles.values())


def score(data):
    if type(data) is dict and data.keys() == {"ellipse"}:
        return ellipse_score(data["ellipse"])
    return rational_score(data)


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
