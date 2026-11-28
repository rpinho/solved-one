"""Verify Perfect phylogeny · six-clone weighted increment gap using only exact arithmetic."""

from fractions import Fraction
from itertools import product
from math import lcm
import re

# Columns are fixed scaled increments of true clone abundances, in units 1/100.
INCREMENTS = (
    (10, 1, 0, 0, 1, -1),
    (1, 10, -1, 0, 1, 0),
    (0, 2, 10, 1, -1, 1),
    (1, 0, -1, 10, 1, 0),
    (-1, -1, 0, 1, 10, -1),
    (0, 1, 1, -1, 0, 10),
)
TRUTH = (-1, 0, 1, 0, 3, 1)
COUNT = len(TRUTH)
RATIONAL = re.compile(r"[0-9]{1,80}(?:/[1-9][0-9]{0,79})?")


def ancestor_masks(parents):
    result = []
    for leaf in range(COUNT):
        node = leaf
        mask = 1 << node
        while node:
            node = parents[node]
            bit = 1 << node
            if mask & bit:
                return None
            mask |= bit
        result.append(mask)
    return result


def observed_increments():
    paths = ancestor_masks(TRUTH)
    return [
        [sum(value for descendant, value in enumerate(column) if paths[descendant] & (1 << node))
         for column in zip(*INCREMENTS)]
        for node in range(COUNT)
    ]


def competitor_gaps():
    observed = observed_increments()
    reference_energy = [sum(value**2 for value in row) for row in INCREMENTS]
    for rest in product(range(COUNT), repeat=COUNT - 1):
        parents = (-1, *rest)
        if parents == TRUTH or ancestor_masks(parents) is None:
            continue
        children = [[] for _ in range(COUNT)]
        for child, parent in enumerate(parents[1:], start=1):
            children[parent].append(child)
        yield tuple(sum(
            (value - sum(observed[child][t] for child in children[node]))**2
            for t, value in enumerate(observed[node])
        ) - reference_energy[node] for node in range(COUNT))


def score(doc):
    require(type(doc) is dict and set(doc) == {"weights"}, "expected weights")
    raw = doc["weights"]
    require(type(raw) is list and len(raw) == COUNT, "expected six weights")
    require(all(type(x) is str and RATIONAL.fullmatch(x) for x in raw), "expected rational strings")
    weights = [Fraction(x) for x in raw]
    require(all(x >= Fraction(1, 20) for x in weights), "weight below 1/20")
    require(sum(weights) == 1, "weights must sum to one")
    denominator = lcm(*(weight.denominator for weight in weights))
    units = [int(weight * denominator) for weight in weights]
    worst = min(sum(a * b for a, b in zip(gap, units)) for gap in competitor_gaps())
    return Fraction(worst, denominator * 10_000)


def better(candidate, incumbent):
    return candidate > incumbent


def display(value):
    return f"worst squared-increment gap ≥ {value}"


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
