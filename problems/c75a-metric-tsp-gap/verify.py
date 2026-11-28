"""Check a metric TSP subtour-LP integrality gap certificate using exact arithmetic."""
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

SYMBOL = 'C75a'
INEQUALITY = '≥'
DIRECTION = 1

from math import lcm


def score(doc):
    if type(doc) is dict and "left_cycle" in doc:
        fields(doc,"left_cycle","right_cycle")
        left,right = doc["left_cycle"],doc["right_cycle"]
        require(type(left) is list and type(right) is list, "expected two terminal cycles")
        m = len(left)
        require(m in (3,5,7,9) and len(right) == m, "need equally sized odd terminal cycles")
        for cycle in (left,right):
            require({integer(v,0,m-1) for v in cycle} == set(range(m)), "cycle must visit each rail once")
        # Use paths of length L joining corresponding terminals, each
        # of weight one. The cycles have edge weight one half. Every proper
        # cut has weight at least two. An even closed walk uses at least one
        # of the odd number of rails an even number of times on every edge.
        # Thus the tour costs at least (m+1)L-2, the LP at most m(L+1).
        return Fraction(m+1,m)
    fields(doc,"distances","weights")
    c,x = doc["distances"],doc["weights"]
    require(type(c) is list and type(x) is list and 3 <= len(c) == len(x) <= 15,
            "expected two matrices with common order 3 to 15")
    n = len(c)
    for matrix in (c,x):
        require(all(type(row) is list and len(row) == n for row in matrix), "expected square matrices")
    c,x = [[list(map(rational,row)) for row in matrix] for matrix in (c,x)]
    require(all(c[i][j] == c[j][i] and x[i][j] == x[j][i] and c[i][j] >= 0 and x[i][j] >= 0
                for i in range(n) for j in range(n)), "expected symmetric nonnegative matrices")
    require(all(not c[i][i] and not x[i][i] for i in range(n)), "diagonal must be zero")
    require(all(c[i][j] <= c[i][k]+c[k][j] for i in range(n) for j in range(n) for k in range(n)),
            "distance violates triangle inequality")
    require(all(sum(row) == 2 for row in x), "fractional degree is not two")
    cden = lcm(*(q.denominator for row in c for q in row))
    xden = lcm(*(q.denominator for row in x for q in row))
    require(max(cden.bit_length(),xden.bit_length()) <= 4096, "common denominator too large")
    c = [[int(q*cden) for q in row] for row in c]
    x = [[int(q*xden) for q in row] for row in x]
    length = 1 << (n-1)
    inside = [0]*length
    paths = [None]*length
    paths[0] = {}
    for mask in range(1,length):
        bit = mask & -mask
        other = mask ^ bit
        added = bit.bit_length()
        ids = [i+1 for i in range(n-1) if mask >> i & 1]
        inside[mask] = inside[other] + sum(x[added][v] for v in ids)
        require(inside[mask] <= (len(ids)-1)*xden, "fractional solution violates a cut")
        paths[mask] = {
            i: min((p+c[j][i] for j,p in paths[mask ^ (1 << (i-1))].items()),default=c[0][i])
            for i in ids
        }
    tour = min(size+c[v][0] for v,size in paths[-1].items())
    lp = sum(c[i][j]*x[i][j] for i in range(n) for j in range(i))
    require(lp > 0, "fractional objective must be positive")
    return Fraction(tour*xden,lp)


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
