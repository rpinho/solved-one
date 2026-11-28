"""Verify Perfect phylogeny · minimum identifying sample panel using only exact arithmetic."""

TRUTH = (-1, 0, 0, 1, 1, 2, 2, 6)
OBSERVATIONS = ((87, 38, 34, 16, 4, 5, 11, 2), (84, 36, 37, 14, 12, 7, 17, 9), (62, 23, 33, 8, 12, 3, 19, 9), (71, 28, 39, 1, 17, 10, 16, 6), (92, 34, 57, 11, 9, 10, 29, 17), (71, 18, 47, 7, 7, 4, 29, 10), (86, 36, 40, 9, 13, 9, 15, 14), (78, 22, 38, 11, 2, 10, 23, 4), (81, 28, 37, 18, 7, 10, 25, 17), (88, 27, 49, 2, 10, 16, 21, 7), (67, 24, 36, 5, 2, 9, 9, 8), (95, 28, 53, 2, 17, 9, 31, 18), (70, 20, 40, 6, 12, 15, 22, 8), (61, 26, 30, 17, 3, 7, 6, 4), (93, 48, 40, 15, 14, 6, 28, 17), (100, 38, 44, 5, 14, 10, 26, 16))

from fractions import Fraction
import re

RATIONAL = re.compile(r"[0-9]{1,60}(?:/[1-9][0-9]{0,59})?")
CLONES = len(TRUTH)
SAMPLES = len(OBSERVATIONS)


def is_tree(parents):
    if (type(parents) is not list or len(parents) != CLONES or any(type(x) is not int for x in parents)
            or parents[0] != -1 or any(not 0 <= parent < CLONES for parent in parents[1:])):
        return False
    for start in range(1, CLONES):
        seen = {start}
        node = start
        while node:
            node = parents[node]
            if node in seen:
                return False
            seen.add(node)
    return True


def compatible(parents, observation):
    unused = list(observation)
    for child, parent in enumerate(parents[1:], 1):
        unused[parent] -= observation[child]
    return min(unused) >= 0


def alternative_exists(samples):
    rows = [OBSERVATIONS[index] for index in samples]
    allowed = {
        child: [parent for parent in range(CLONES) if parent != child
                and all(row[parent] >= row[child] for row in rows)]
        for child in range(1, CLONES)
    }
    order = sorted(allowed, key=lambda child: len(allowed[child]))
    parents = [-1] * CLONES
    available = [list(row) for row in rows]

    def find(depth):
        if depth == len(order):
            return parents != list(TRUTH) and is_tree(parents)
        child = order[depth]
        for parent in allowed[child]:
            if all(remainder[parent] >= row[child] for remainder, row in zip(available, rows)):
                parents[child] = parent
                for remainder, row in zip(available, rows):
                    remainder[parent] -= row[child]
                if find(depth + 1):
                    return True
                for remainder, row in zip(available, rows):
                    remainder[parent] += row[child]
                parents[child] = -1
        return False

    return find(0)


def proves_minimal(entries, size):
    require(type(entries) is list and 1 <= len(entries) <= 256, "expected 1 to 256 dual entries")
    sums = [Fraction(0)] * SAMPLES
    weights = []
    seen = set()
    for entry in entries:
        require(type(entry) is dict and set(entry) == {"parents", "weight"}, "expected tree and weight")
        parents, raw = entry["parents"], entry["weight"]
        require(is_tree(parents) and tuple(parents) != TRUTH, "invalid dual tree")
        require(tuple(parents) not in seen, "duplicate dual tree")
        seen.add(tuple(parents))
        require(type(raw) is str and RATIONAL.fullmatch(raw), "invalid dual weight")
        weight = Fraction(raw)
        require(0 < weight <= 1, "dual weight outside (0, 1]")
        weights.append(weight)
        for index, observation in enumerate(OBSERVATIONS):
            if not compatible(parents, observation):
                sums[index] += weight
    require(max(sums) <= 1, "a sample excludes more than one unit of dual weight")
    require(sum(weights) > size - 1, "total dual weight does not prove minimality")
    return True


def score(doc):
    require(type(doc) is dict and set(doc) in ({"samples"}, {"samples", "lower_bound"}),
            "expected samples and an optional lower bound")
    samples = doc["samples"]
    require(type(samples) is list and 1 <= len(samples) <= SAMPLES
            and all(type(index) is int and 0 <= index < SAMPLES for index in samples)
            and len(samples) == len(set(samples)), "invalid sample indices")
    require(all(compatible(TRUTH, OBSERVATIONS[index]) for index in samples),
            "reference tree is infeasible on the selected samples")
    require(not alternative_exists(samples), "the selection admits an alternative tree")
    proved = "lower_bound" in doc and proves_minimal(doc["lower_bound"], len(samples))
    return len(samples), proved


def better(candidate, incumbent):
    return candidate[0] < incumbent[0] or candidate == (incumbent[0], True) and not incumbent[1]


def display(result):
    count, proved = result
    return f"{count} samples (proven minimum)" if proved else f"minimum ≤ {count} samples"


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
