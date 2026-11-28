"""Certify an integer cut on the fixed Gset G63 graph."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
VERTICES = 7000
EDGES = 41459


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "duplicate JSON key")
        result[key] = value
    return result


def read(path):
    require(path.is_file() and path.stat().st_size <= 2_000_000, "expected a file of at most 2 MB")
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)


def graph():
    with (ROOT / "best" / "G63.mtx").open(encoding="ascii") as source:
        require(source.readline().split() == ["%%MatrixMarket", "matrix", "coordinate", "pattern", "symmetric"],
                "invalid G63 matrix header")
        rows = (line.split() for line in source if line.strip() and not line.startswith("%"))
        require(next(rows, []) == [str(VERTICES), str(VERTICES), str(EDGES)], "wrong G63 matrix dimensions")
        edges = [(int(i) - 1, int(j) - 1) for i, j in rows]
    require(len(edges) == EDGES and len(set(edges)) == EDGES, "wrong G63 edge count")
    require(all(0 <= j < i < VERTICES for i, j in edges), "invalid G63 edge")
    return edges


def score(doc, edges):
    require(type(doc) is dict and doc.keys() == {"sides"}, "expected only the sides field")
    sides = doc["sides"]
    require(type(sides) is list and len(sides) == VERTICES, f"expected {VERTICES} vertex assignments")
    require(all(type(side) is int and side in (0, 1) for side in sides), "expected side integers 0 or 1")
    return sum(sides[i] != sides[j] for i, j in edges)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--baseline", action="store_true")
    args = parser.parse_args()
    try:
        assignment = read(args.file)
        edges = graph()
        candidate = score(assignment, edges)
        if not args.baseline:
            record = read(ROOT / "best" / "record.json")
            incumbent = score(read(ROOT / "best" / record["active"]), edges)
            if candidate <= incumbent:
                print("No improvement: the cut weight did not increase")
                return 1
        print(json.dumps({"value": f"cut ≥ {candidate}"}, ensure_ascii=False))
        return 0
    except (OSError, ValueError, ArithmeticError, RecursionError) as exc:
        print(f"Invalid certificate: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
