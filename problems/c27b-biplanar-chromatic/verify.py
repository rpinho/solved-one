"""Check a chromatic number of biplanar graphs certificate using exact arithmetic."""
import argparse
from fractions import Fraction
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MAX_BYTES = 2_000_000


def require(condition, message):
    if not condition:
        raise ValueError(message)


def fields(obj, *names):
    require(type(obj) is dict and set(obj) == set(names), "unexpected certificate fields")


def integer(value, lower, upper):
    require(type(value) is int and lower <= value <= upper, "integer out of range")
    return value


def rational(value):
    if type(value) is int:
        return Fraction(integer(value, -(10**80), 10**80))
    require(type(value) is str and 0 < len(value) <= 162, "expected a short integer or fraction")
    parts = value.split("/")
    require(len(parts) <= 2 and all(p.isascii() and p.removeprefix("-").isdigit() for p in parts),
            "expected an integer or fraction")
    return Fraction(value)


def no_duplicates(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "duplicate JSON key")
        result[key] = value
    return result


def read(path):
    require(path.is_file() and path.stat().st_size <= MAX_BYTES, "expected a file of at most 2 MB")
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=no_duplicates)


def compare(a, b):
    return (a > b) - (a < b)


def display(value):
    return f"{SYMBOL} {INEQUALITY} {value}"

SYMBOL = 'C27b'
INEQUALITY = '≥'
DIRECTION = 1


def colorable(adjacency, k):
    """Exact DSATUR search with only one representative for unused colours."""
    n = len(adjacency)
    colors = [-1]*n
    tested = 0

    def visit(left, used):
        nonlocal tested
        if not left:
            return True
        tested += 1
        require(tested <= 400_000, "coloring search exceeds the checker budget")
        best = None
        for v in left:
            unavailable = {colors[u] for u in adjacency[v] if colors[u] >= 0}
            if len(unavailable) == k:
                return False
            priority = len(unavailable), len(adjacency[v])
            if best is None or priority > best[0]:
                best = priority, v, unavailable
        _, v, unavailable = best
        left.remove(v)
        for color in range(min(k,used+1)):
            if color in unavailable:
                continue
            colors[v] = color
            if visit(left,max(used,color+1)):
                return True
        colors[v] = -1
        left.add(v)
        return False

    return visit(set(range(n)),0)


def layer(rotations, n):
    require(type(rotations) is list and len(rotations) == n, "expected one rotation list per vertex")
    positions = []
    for v,row in enumerate(rotations):
        require(type(row) is list and len(row) < n, "invalid rotation list")
        row = [integer(u,0,n-1) for u in row]
        require(v not in row and len(set(row)) == len(row), "loop or repeated neighbor")
        positions.append({u:i for i,u in enumerate(row)})
    darts = {(v,u) for v in range(n) for u in rotations[v]}
    require(all((u,v) in darts for v,u in darts), "rotation lists are not reciprocal")
    seen = set()
    while len(seen) < n:
        v = next(v for v in range(n) if v not in seen)
        todo, component = [v], {v}
        for w in todo:
            for u in rotations[w]:
                if u not in component:
                    todo.append(u)
                    component.add(u)
        seen |= component
        if len(component) == 1:
            continue
        remaining = {(v,u) for v in component for u in rotations[v]}
        edge_count = len(remaining)//2
        faces = 0
        while remaining:
            start = next(iter(remaining))
            v,u = start
            while (v,u) in remaining:
                remaining.remove((v,u))
                v,u = u, rotations[u][positions[u][v]-1]
            require((v,u) == start, "broken face traversal")
            faces += 1
        require(len(component)-edge_count+faces == 2, "rotation system is not planar")
    return darts


def score(doc):
    fields(doc,"layers")
    data = doc["layers"]
    require(type(data) is list and len(data) == 2 and type(data[0]) is list, "expected two layers")
    n = len(data[0])
    require(1 <= n <= 40, "vertex count out of range")
    darts = layer(data[0],n) | layer(data[1],n)
    adjacency = [set() for _ in range(n)]
    for v,u in darts:
        adjacency[v].add(u)
    for k in range(1,13):
        if colorable(adjacency,k):
            return k
    return 13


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
            if DIRECTION * compare(candidate, incumbent) <= 0:
                print("No improvement: the certified bound did not improve")
                return 1
        print(json.dumps({"value": display(candidate)}, ensure_ascii=False))
        return 0
    except (ValueError, OSError, ArithmeticError, RecursionError) as exc:
        print(f"Invalid certificate: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
