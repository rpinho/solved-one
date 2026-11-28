"""Check a Sidon density in (4,5)-sets certificate using exact arithmetic."""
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

SYMBOL = 'C5b'
INEQUALITY = '≤'
DIRECTION = -1

from itertools import combinations


def score(doc):
    fields(doc,"points")
    values = doc["points"]
    require(type(values) is list and 4 <= len(values) <= 42, "point count out of range")
    values = sorted(map(rational,values))
    require(len(set(values)) == len(values), "repeated point")
    forbidden = set()
    for indices in combinations(range(len(values)),4):
        a,b,c,d = [values[i] for i in indices]
        differences = {b-a,c-a,d-a,c-b,d-b,d-c}
        require(len(differences) >= 5, "four points have fewer than five positive differences")
        if len(differences) == 5:
            forbidden.add(sum(1 << i for i in indices))
    for i,j,k in combinations(range(len(values)),3):
        if values[i]+values[k] == 2*values[j]:
            forbidden.add((1 << i) | (1 << j) | (1 << k))
    forbidden = tuple(sorted(forbidden, key=int.bit_count))
    visited = 0
    best = 0

    def search(mask):
        nonlocal best, visited
        if mask.bit_count() <= best:
            return
        visited += 1
        require(visited <= 150_000, "subset search exceeds the checker budget")
        for edge in forbidden:
            if mask & edge == edge:
                while edge:
                    bit = edge & -edge
                    search(mask ^ bit)
                    edge ^= bit
                return
        best = mask.bit_count()

    search((1 << len(values))-1)
    return Fraction(best,len(values))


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
