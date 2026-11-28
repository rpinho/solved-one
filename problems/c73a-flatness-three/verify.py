"""Check a flatness constant in three dimensions certificate using exact arithmetic."""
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

SYMBOL = 'C73a'
INEQUALITY = '≥'
DIRECTION = 1

from functools import total_ordering
from itertools import combinations, product
from math import prod


@total_ordering
class Quad:
    """An element of Q(sqrt(2)) with exact comparisons."""

    def __init__(self, a, b=0):
        self.a = Fraction(a)
        self.b = Fraction(b)

    def __neg__(self):
        return Quad(-self.a,-self.b)

    def __add__(self, other):
        other = lift(other)
        return Quad(self.a+other.a,self.b+other.b)

    __radd__ = __add__

    def __sub__(self, other):
        return self + -lift(other)

    def __mul__(self, other):
        other = lift(other)
        return Quad(self.a*other.a+2*self.b*other.b,self.a*other.b+self.b*other.a)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = lift(other)
        norm = other.a**2-2*other.b**2
        return self * Quad(other.a/norm,-other.b/norm)

    def __eq__(self, other):
        other = lift(other)
        return self.a == other.a and self.b == other.b

    def __lt__(self, other):
        value = self-other
        a,b = value.a,value.b
        if a <= 0 and b <= 0:
            return bool(a or b)
        if a >= 0 and b >= 0:
            return False
        if a < 0:
            return a*a > 2*b*b
        return a*a < 2*b*b

    def __abs__(self):
        return -self if self < 0 else self

    def floor(self):
        limit = abs(self.a)+2*abs(self.b)
        hi = limit.numerator//limit.denominator+2
        lo = -hi
        while hi-lo > 1:
            mid = (lo+hi)//2
            if Quad(mid) <= self:
                lo = mid
            else:
                hi = mid
        return lo


def lift(v):
    return v if type(v) is Quad else Quad(v)


def parse(v):
    if type(v) is list:
        require(len(v) == 2, "expected rational pair in Q(sqrt(2))")
        return Quad(*map(rational,v))
    return Quad(rational(v))


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def minus(a,b):
    return tuple(x-y for x,y in zip(a,b))


def cross(a,b):
    return tuple(a[j]*b[k]-a[k]*b[j] for j,k in ((1,2),(2,0),(0,1)))


def score(doc):
    fields(doc,"vertices")
    raw = doc["vertices"]
    require(type(raw) is list and 4 <= len(raw) <= 18, "vertex count out of range")
    require(all(type(v) is list and len(v) == 3 for v in raw), "expected three coordinates")
    pts = [tuple(map(parse,v)) for v in raw]
    require(len({tuple((x.a,x.b) for x in p) for p in pts}) == len(pts), "duplicate vertex")
    basis = None
    for q,r,s in combinations(pts[1:],3):
        a,b,c = (minus(v,pts[0]) for v in (q,r,s))
        determinant = dot(a,cross(b,c))
        if determinant != 0:
            basis = a,b,c
            break
    require(basis is not None, "polytope has no interior")

    planes = {}
    for p,q,r in combinations(pts,3):
        normal = cross(minus(q,p),minus(r,p))
        if all(x == 0 for x in normal):
            continue
        offset = dot(normal,p)
        signs = [dot(normal,v)-offset for v in pts]
        if max(signs) > 0 and min(signs) < 0:
            continue
        ids = tuple(i for i,s in enumerate(signs) if s == 0)
        if max(signs) > 0:
            normal = tuple(-x for x in normal)
            offset = -offset
        planes[ids] = normal,offset
    ranges = [range(-(-min(axis)).floor(),max(axis).floor()+1) for axis in zip(*pts)]
    require(prod(len(r) for r in ranges) <= 40_000, "lattice point search exceeds checker budget")
    for point in product(*ranges):
        require(any(dot(n,point) >= c for n,c in planes.values()), "interior lattice point")

    def width(u):
        values = [dot(u,p) for p in pts]
        return max(values)-min(values)

    best = min(width(u) for u in ((1,0,0),(0,1,0),(0,0,1)))
    a,b,c = basis
    columns = [cross(b,c),cross(c,a),cross(a,b)]
    bounds = [(best*sum(abs(v/determinant) for v in row)).floor() for row in zip(*columns)]
    require(prod(2*b+1 for b in bounds) <= 60_000, "lattice direction search exceeds checker budget")
    for u in product(*(range(-b,b+1) for b in bounds)):
        if any(u):
            best = min(best,width(u))
    return best


def display(value):
    if value == Quad(2,1):
        return f"{SYMBOL} ≥ 2+sqrt(2)"
    return f"{SYMBOL} ≥ {value.a} + ({value.b}) sqrt(2)"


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
