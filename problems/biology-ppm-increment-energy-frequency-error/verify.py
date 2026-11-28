"""Verify Perfect phylogeny · frequency error defeating the increment-energy filter using only exact arithmetic."""

RULE = 'squared increments'

from fractions import Fraction
import re

# Figure 1 observations in tenths, in mutation-major order.
OBSERVED = tuple(tuple(Fraction(x, 10) for x in row) for row in (
    (10, 10, 10, 10), (3, 6, 8, 10), (2, 3, 4, 5), (1, 1, 1, 0),
))
TRUTH = (-1, 0, 1, 0)
RATIONAL = re.compile(r"[0-9]{1,80}(?:/[1-9][0-9]{0,79})?")


def ancestors(parents):
    result = []
    for node in range(4):
        seen = {node}
        while node:
            node = parents[node]
            require(node not in seen, "parent pointers contain a cycle")
            seen.add(node)
        result.append(seen)
    return result


def abundance_rows(raw):
    require(type(raw) is list and len(raw) == 4, "expected four clone rows")
    rows = []
    for row in raw:
        require(type(row) is list and len(row) == 4, "expected four time samples")
        require(all(type(x) is str and RATIONAL.fullmatch(x) for x in row),
                "abundances must be nonnegative rational strings")
        rows.append(tuple(Fraction(x) for x in row))
    require(all(sum(column) == 1 for column in zip(*rows)), "samples must sum to one")
    return rows


def score(doc):
    require(type(doc) is dict and set(doc) == {"parents", "abundances"}, "expected parents and abundances")
    raw = doc["parents"]
    require(type(raw) is list and len(raw) == 4 and all(type(x) is int for x in raw)
            and raw[0] == -1 and all(0 <= x < 4 for x in raw[1:]), "expected a tree rooted at zero")
    parents = tuple(raw)
    paths = ancestors(parents)
    require(parents != TRUTH, "expected an alternative to the reference tree")
    abundances = abundance_rows(doc["abundances"])
    reconstructed = tuple(tuple(
        sum(abundances[child][t] for child, path in enumerate(paths) if node in path)
        for t in range(4)) for node in range(4))
    if RULE == "total variation":
        total = sum(abs(b - a) for row in abundances for a, b in zip(row, row[1:]))
        require(total <= Fraction(3, 2), "total variation exceeds 3/2")
    else:
        energy = sum((b - a)**2 for row in abundances for a, b in zip(row, row[1:]))
        require(energy <= Fraction(6, 25), "increment energy exceeds 6/25")
    return max(abs(x - y) for a, b in zip(OBSERVED, reconstructed) for x, y in zip(a, b))


def better(candidate, incumbent):
    return candidate < incumbent


def display(value):
    return f"maximum frequency change ≤ {value}"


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
