"""Check a Conway’s thrackle constant certificate using exact arithmetic."""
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

SYMBOL = 'C78a'
INEQUALITY = '≥'
DIRECTION = 1

from itertools import combinations, product


def orient(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])


def on_segment(a,b,c):
    return orient(a,b,c) == 0 and all(min(x,y) <= z <= max(x,y) for x,y,z in zip(a,b,c))


def intersection(first,second,common=()):
    a,b = first
    c,d = second
    if orient(a,b,c)*orient(a,b,d) < 0 and orient(c,d,a)*orient(c,d,b) < 0:
        return 1
    for p,q,r in ((a,b,c),(a,b,d),(c,d,a),(c,d,b)):
        require(r in common or not on_segment(p,q,r), "touch or overlap outside a shared endpoint")
    return 0


def point(row):
    require(type(row) is list and len(row) == 2, "expected planar coordinates")
    return tuple(map(rational,row))


def score(doc):
    fields(doc,"points","edges")
    points,edges = doc["points"],doc["edges"]
    require(type(points) is list and 2 <= len(points) <= 70, "vertex count out of range")
    points = list(map(point,points))
    require(len(set(points)) == len(points), "repeated point")
    require(type(edges) is list and 1 <= len(edges) <= 100, "edge count out of range")
    checked = []
    seen = set()
    total_segments = 0
    for edge in edges:
        require(type(edge) is list and len(edge) == 3 and type(edge[2]) is list,
                "edge must contain two indices and a bend list")
        a,b = (integer(i,0,len(points)-1) for i in edge[:2])
        require(a != b, "loop edge")
        key = tuple(sorted((a,b)))
        require(key not in seen, "repeated edge")
        seen.add(key)
        require(len(edge[2]) <= 20, "too many bends")
        path = [points[a],*map(point,edge[2]),points[b]]
        require(len(set(path)) == len(path), "path visits the same point twice")
        segments = list(zip(path,path[1:]))
        total_segments += len(segments)
        require(total_segments <= 350, "segment count out of range")
        for p,q in segments:
            require(all(i in key or not on_segment(p,q,r) for i,r in enumerate(points)),
                    "edge passes through another vertex")
        for (i,first),(j,second) in combinations(enumerate(segments),2):
            allowed = (first[1],) if j == i+1 else ()
            require(not intersection(first,second,allowed), "edge crosses itself")
        checked.append((key,segments))

    for (first,path),(second,other) in combinations(checked,2):
        endpoints = tuple(points[i] for i in set(first) & set(second))
        count = sum(intersection(a,b,endpoints) for a,b in product(path,other))
        require(count + len(endpoints) == 1, "two edges must meet exactly once")
    return Fraction(len(seen),len(points))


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
