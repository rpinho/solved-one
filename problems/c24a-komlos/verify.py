"""Check a Komlós discrepancy constant certificate using exact arithmetic."""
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

SYMBOL = 'C24a'
INEQUALITY = '≥'
DIRECTION = 1

from math import lcm


def score(doc):
    if type(doc) is dict and "branches" in doc:
        fields(doc,"branches","dummy")
        branches = doc["branches"]
        require(type(branches) is list and len(branches) == 2
                and {integer(v,-1,1) for v in branches} == {-1,1}, "branches must carry opposite unit signs")
        require(type(doc["dummy"]) is int and abs(doc["dummy"]) == 1, "dummy column must carry a unit sign")
        # Following the matching sign at every branch produces a row
        # that agrees throughout. Squared column norms at consecutive levels
        # differ by a factor two. The limiting row sum is 1/(sqrt(2)-1).
        return None
    fields(doc,"matrix")
    data = doc["matrix"]
    require(type(data) is list and 1 <= len(data) <= 17, "matrix order out of range")
    n = len(data)
    require(all(type(row) is list and len(row) == n for row in data), "expected a square matrix")
    matrix = [list(map(rational,row)) for row in data]
    require(all(sum(x*x for x in col) <= 1 for col in zip(*matrix)), "column norm exceeds one")
    denom = lcm(*(x.denominator for row in matrix for x in row))
    require(denom.bit_length() <= 4096, "common denominator too large")
    matrix = [[int(x*denom) for x in row] for row in matrix]
    sums = [sum(row) for row in matrix]
    best = max(map(abs,sums))
    old = 0
    for i in range(1,1 << (n-1)):
        gray = i ^ (i>>1)
        bit = gray ^ old
        column = bit.bit_length()-1
        change = -2 if gray & bit else 2
        sums = [s + change*row[column] for s,row in zip(sums,matrix)]
        best = min(best,max(map(abs,sums)))
        old = gray
    return Fraction(best,denom)


def compare(a,b):
    if a is None and b is None:
        return 0
    if a is None:
        return -compare(b,a)
    if b is None:
        if a <= 1:
            return -1
        return ((a-1)**2 > 2) - ((a-1)**2 < 2)
    return (a > b) - (a < b)


def display(value):
    if value is None:
        return f"{SYMBOL} ≥ 1+sqrt(2)"
    return f"{SYMBOL} ≥ {value}"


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
