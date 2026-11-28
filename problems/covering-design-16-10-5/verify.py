"""Verify an explicit covering design using exact subset enumeration."""

import argparse
from itertools import combinations
import json
from math import comb
from pathlib import Path


def count_covering(blocks, v, k, t):
    if type(blocks) is not list:
        raise ValueError("expected a JSON array of blocks")

    covered = set()
    for block in blocks:
        if (type(block) is not list or len(block) != k
                or any(type(point) is not int or not 1 <= point <= v for point in block)
                or len(set(block)) != k):
            raise ValueError(f"each block must contain {k} distinct points in 1..{v}")
        covered.update(combinations(sorted(block), t))

    # Every tuple in covered is an increasing t-subset of 1..v.
    # Its cardinality reaches the universe size exactly when all are covered.
    missing = comb(v, t) - len(covered)
    if missing:
        raise ValueError(f"uncovered {t}-subsets: {missing}")
    return len(blocks)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", action="store_true")
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    record_path = Path(__file__).resolve().parent / "best" / "record.json"

    try:
        record = json.loads(record_path.read_text(encoding="utf-8"))
        v, k, t = (record["params"][key] for key in ("v", "k", "t"))
        incumbent = int(record["value"])
        blocks = json.loads(args.file.read_text(encoding="utf-8"))
        score = count_covering(blocks, v, k, t)
        if args.baseline and record.get("certificate") != "withheld" and score != incumbent:
            raise ValueError(f"baseline has {score} blocks, record says {incumbent}")
        if not args.baseline and score >= incumbent:
            print("No improvement: not strictly better")
            return 1
    except (OSError, KeyError, TypeError, ValueError, RecursionError) as exc:
        print(f"Invalid certificate: {exc}")
        return 2

    print(json.dumps({"value": str(score)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
