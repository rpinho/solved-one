"""Check a Erdős maximum-term constant certificate using exact arithmetic."""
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

SYMBOL = 'C51a'
INEQUALITY = '≥'
DIRECTION = 1

def fixed(x,scale):
    x = Fraction(x)*scale
    return x.numerator//x.denominator,-(-x.numerator//x.denominator)


def interval_multiply(a,b,scale):
    products = [x*y for x in a for y in b]
    return min(products)//scale,-(-max(products)//scale)


def interval_divide(a,n):
    return a[0]//n,-(-a[1]//n)


def interval_add(a,b):
    return a[0]+b[0],a[1]+b[1]


def interval_negate(a):
    return -a[1],-a[0]
def positive(poly, width, context):
    """Certify nonnegativity over [0,width] by exact Bernstein subdivision."""
    while len(poly)>1 and not poly[-1]:
        poly.pop()
    n = len(poly)-1
    binomials = [comb(n,i) for i in range(n+1)]
    denom = lcm(*binomials)
    fixed = [c*width**i*(denom//bi) for i,(c,bi) in enumerate(zip(poly,binomials))]
    bounds = [sum(fixed[i]*comb(j,i) for i in range(j+1)) for j in range(n+1)]
    work = [(bounds,0)]
    visits = 0
    while work:
        row,depth = work.pop()
        if min(row) >= 0:
            continue
        visits += 1
        require(min(row[0],row[-1]) >= 0, f"{context} is below its bound")
        require(visits <= 512 and depth <= 26, f"could not enclose {context}")
        low, high = [row[0]<<n], [row[-1]<<n]
        for i in range(n):
            row = [a+b for a,b in zip(row,row[1:])]
            low.append(row[0] << (n-i-1))
            high.append(row[-1] << (n-i-1))
        work.extend(((low,depth+1),(high[::-1],depth+1)))


from math import comb, lcm


def cos_angle(alpha,scale):
    """Bound cosine by fixed-point Taylor interval arithmetic."""
    factor = fixed(alpha**2,scale)
    term = (scale,scale)
    total = (0,0)
    n = 100
    for k in range(n):
        total = interval_add(total,term if k%2 == 0 else interval_negate(term))
        term = interval_divide(interval_multiply(term,factor,scale),(2*k+1)*(2*k+2))
    # For alpha <= 8 the terms decrease after the truncation.
    return total[0],total[1]+term[1]


def score(doc):
    fields(doc,"scale","angle","terms","cap")
    base,angle,cap = (rational(doc[k]) for k in ("scale","angle","cap"))
    n = integer(doc["terms"],3,14)
    require(2 <= base <= 8 and 0 <= angle <= 8, "scale or angle outside supported range")
    triangles = [j*(j+1)//2 for j in range(n+2)]
    tail = 2*base**(-triangles[n+1])/(1-base**(-n-2))
    require(cap > tail, "cap is below the tail allowance")
    fixed_scale = 1 << 320
    first = cos_angle(angle,fixed_scale)
    multiples = [(fixed_scale,fixed_scale), first]
    for _ in range(2,triangles[n]+1):
        a,b = interval_multiply(first,multiples[-1],fixed_scale)
        multiples.append(interval_add((2*a,2*b),interval_negate(multiples[-2])))

    # cos((2j+1) theta) = cos(theta) R_j(cos(theta)^2).
    polynomials = [[1],[-3,4]]
    for _ in range(2,n+1):
        prior = polynomials[-1]
        nxt = [0]*(len(prior)+1)
        for i,c in enumerate(prior):
            nxt[i] -= 2*c
            nxt[i+1] += 4*c
        for i,c in enumerate(polynomials[-2]):
            nxt[i] -= c
        polynomials.append(nxt)

    highest = [0]*(2*n+2)
    for i,first_poly in enumerate(polynomials):
        for j in range(i,n+1):
            magnitude = base**(-triangles[i]-triangles[j])*(4 if i==j else 8)
            lo,hi = multiples[triangles[j]-triangles[i]]
            for a,u in enumerate(first_poly):
                for b,v in enumerate(polynomials[j]):
                    weight = magnitude*u*v
                    if weight >= 0:
                        highest[a+b+1] += weight*hi
                    else:
                        highest[a+b+1] += weight*lo
    # On [0,1] an upper bound for every power coefficient bounds Q.
    gap = [-Fraction(c,fixed_scale) for c in highest]
    gap[0] += (cap-tail)**2
    denom = lcm(*(v.denominator for v in gap))
    positive([int(x*denom) for x in gap],1,"squared-modulus cap")
    return 1/cap


def display(value):
    scale = 10**21
    v = value*scale
    digits = v.numerator//v.denominator
    return f"{SYMBOL} ≥ {digits//scale}.{digits%scale:021d}"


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
