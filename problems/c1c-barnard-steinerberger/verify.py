"""Check a Barnard–Steinerberger autocorrelation constant certificate using exact arithmetic."""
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

SYMBOL = 'C1c'
INEQUALITY = '≥'
DIRECTION = 1

from math import comb, lcm


def bounded_lcm(denominators, bits, message):
    common = 1
    for denominator in denominators:
        common = lcm(common, denominator)
        require(common.bit_length() <= bits, message)
    return common


def coefficient(v):
    require((type(v) is int and v.bit_length() <= 100) or
            (type(v) is str and 1 <= len(v) <= 1000), "coefficient size out of range")
    if type(v) is str:
        parts = v.split("/")
        require(len(parts) <= 2 and all(p.isascii() and p.removeprefix("-").isdigit() for p in parts),
                "expected rational coefficient")
    return Fraction(v)


def normalize(poly, offset, scale):
    """Return the power coefficients after substituting offset+scale*x."""
    degree = len(poly)-1
    powers = [offset**i for i in range(degree+1)]
    return [scale**i * sum(c*comb(j,i)*powers[j-i] for j,c in enumerate(poly) if j >= i and c)
            for i in range(degree+1)]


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


def primitives(p, q, ap, bq, shift, mult):
    """An antiderivative at each of the four possible overlap endpoints.

    In local coordinates x and y=x+u, the same primitive may be obtained
    by integrating p(x)q(x+u) or p(y-u)q(y), taking zero at x=0.
    Factors mult/(i+j-k+1) clear integration denominators.
    """
    n = len(p)+len(q)
    left, right, origin = [0]*n,[0]*n,[0]*n
    power_a = [ap**i for i in range(n)]
    power_b = [bq**i for i in range(n)]
    for i, ci in enumerate(p):
        if not ci:
            continue
        for j, cj in enumerate(q):
            if not cj:
                continue
            factor = ci*cj
            order = i+j+1
            for k in range(j+1):
                e = order-k
                left[k] += factor*comb(j,k)*(mult//e)*power_a[e]
            for k in range(i+1):
                e = order-k
                value = factor*(-1)**k*comb(i,k)*(mult//e)
                right[k] += value*power_b[e]
                origin[order] += value
    # b=0 uses the second primitive's integration constant; a=0 uses zero.
    b_lo = normalize([-c for c in origin],shift,1)
    b_hi = normalize([v-c for v,c in zip(right,origin)],shift,1)
    a_hi = normalize(left,shift,1)
    return a_hi,b_lo,b_hi


def score(doc):
    fields(doc,"pieces","minimum")
    rows = doc["pieces"]
    require(type(rows) is list and 1 <= len(rows) <= 16, "piece count out of range")
    if type(doc["minimum"]) not in (str,int):
        raise ValueError("expected rational lower threshold")
    threshold = coefficient(doc["minimum"])
    require(threshold > 0, "minimum must be positive")
    parsed = []
    end = None
    for row in rows:
        require(type(row) is list and len(row) == 3, "expected left, right and coefficient list")
        lo, hi, coeffs = row
        lo, hi = coefficient(lo), coefficient(hi)
        require(-8 <= lo < hi <= 8 and (end is None or end <= lo), "empty, overlapping or unordered pieces")
        require(type(coeffs) is list and 1 <= len(coeffs) <= 21, "degree exceeds 20")
        parsed.append((lo,hi,list(map(coefficient,coeffs))))
        end = hi
    grid = bounded_lcm((x.denominator for lo,hi,_ in parsed for x in (lo,hi)),
                       160, "endpoint denominator too large")
    powers = [grid**i for i in range(21)]
    parsed = [(int(lo*grid),int(hi*grid),[c/powers[i] for i,c in enumerate(poly)])
              for lo,hi,poly in parsed]
    denom = bounded_lcm((c.denominator for _,_,poly in parsed for c in poly),
                        4400, "coefficient denominator too large")
    pieces = [(lo,hi,[int(c*denom) for c in poly]) for lo,hi,poly in parsed]
    integral = 0
    for lo,hi,poly in pieces:
        positive(poly[:],hi-lo,"piece height")
        integral += sum(Fraction(c*(hi-lo)**(i+1),(i+1)*grid*denom) for i,c in enumerate(poly))
    require(integral > 0, "zero integral")

    maximum_degree = max(len(poly)-1 for _,_,poly in pieces)
    size = 2*maximum_degree+2
    mult = lcm(*range(1,size))
    correlation_scale = mult*grid*denom**2
    marks = {0,grid}
    terms = []
    for i,(a,b,p) in enumerate(pieces):
        for c,d,q in pieces[i:]:
            start = c-b
            stop = d-a
            if start >= grid or stop <= 0:
                continue
            ends = start,c-a,d-b,stop
            marks.update(x for x in ends if 0 < x < grid)
            terms.append((ends,primitives(p,q,b-a,d-c,a-c,mult)))
    mesh = sorted(marks)
    for lo,hi in zip(mesh,mesh[1:]):
        mid = lo+hi
        coeffs = [0]*size
        for (start,lower_switch,upper_switch,stop),(a_hi,b_lo,b_hi) in terms:
            if mid <= 2*start or mid >= 2*stop:
                continue
            upper = a_hi if mid < 2*upper_switch else b_hi
            for k,c in enumerate(upper):
                coeffs[k] += c
            if mid < 2*lower_switch:
                for k,c in enumerate(b_lo):
                    coeffs[k] -= c
        local = normalize(coeffs,lo,1)
        local = [c*threshold.denominator for c in local]
        local[0] -= threshold.numerator*correlation_scale
        positive(local,hi-lo,"autocorrelation")
    return threshold/integral**2


def display(value):
    scale = 10**21
    digits = (value*scale).numerator//(value*scale).denominator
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
