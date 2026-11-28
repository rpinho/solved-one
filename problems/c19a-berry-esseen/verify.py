"""Check a i.i.d. Berry–Esseen constant certificate using exact arithmetic."""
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

SYMBOL = 'C19a'
INEQUALITY = '≥'
DIRECTION = 1

from math import isqrt


def root_bounds(x,bits=144):
    scale = 1 << bits
    x = Fraction(x)
    floor = isqrt((x.numerator << (2*bits))//x.denominator)
    return Fraction(floor,scale),Fraction(floor+1,scale)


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
from collections import Counter
from functools import lru_cache


@lru_cache(maxsize=1)
def pi_bounds():
    """Machin's identity with alternating arctangent series."""
    def atan(q):
        x = Fraction(1,q)
        n = 64
        value = sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(n))
        return value,value+x**(2*n+1)/(2*n+1)

    a,b = atan(5)
    c,d = atan(239)
    return 16*a-4*d,16*b-4*c


def gaussian(z):
    """Enclose Phi(z) for rational z of magnitude at most six."""
    if z < 0:
        lo,hi = gaussian(-z)
        return 1-hi,1-lo
    scale = 1 << 160
    factor = fixed(z*z/2,scale)
    term = fixed(z,scale)
    total = (0,0)
    n = 160
    for k in range(n):
        addend = interval_divide(term,2*k+1)
        total = interval_add(total,addend if k%2 == 0 else interval_negate(addend))
        term = interval_divide(interval_multiply(term,factor,scale),k+1)
    # After 160 terms, successive absolute terms decrease for 0 <= z <= 6.
    total = total[0],total[1]+interval_divide(term,2*n+1)[1]
    pi0,pi1 = pi_bounds()
    a,b = root_bounds(2*pi0)[0],root_bounds(2*pi1)[1]
    return Fraction(1,2)+Fraction(max(total[0],0),scale)/b,Fraction(1,2)+Fraction(total[1],scale)/a


def score(doc):
    if type(doc) is dict and "bernoulli_skew" in doc:
        fields(doc,"bernoulli_skew")
        z = doc["bernoulli_skew"]
        require(type(z) is list and len(z) == 2, "expected a + b sqrt(10)")
        a,b = map(rational,z)
        # This branch certifies the stationary-point witness p=(1-z)/2.
        require(a*a+10*b*b+6*a-1 == 0 and (2*a+6)*b == 0 and a == -3 and b > 0,
                "skew does not satisfy the Esseen extremum equation")
        r0,r1 = root_bounds(10)
        pi0,pi1 = pi_bounds()
        s0,s1 = root_bounds(2*pi0)[0],root_bounds(2*pi1)[1]
        return (r0+3)/(6*s1),(r1+3)/(6*s0)

    fields(doc,"atoms","sample_size","sum","side")
    n = integer(doc["sample_size"],1,20)
    target = integer(doc["sum"],-2560,2560)
    side = doc["side"]
    require(side in ("left","right"), "side must be left or right")
    entries = doc["atoms"]
    require(type(entries) is list and 2 <= len(entries) <= 20, "atom count out of range")
    probabilities = {}
    for pair in entries:
        require(type(pair) is list and len(pair) == 2, "expected lattice coordinate and probability")
        x = integer(pair[0],-128,128)
        p = rational(pair[1])
        require(x not in probabilities and p > 0, "duplicate atom or nonpositive probability")
        probabilities[x] = p
    require(sum(probabilities.values()) == 1, "probabilities must sum to one")
    mean = sum(x*p for x,p in probabilities.items())
    var = sum((x-mean)**2*p for x,p in probabilities.items())
    third = sum(abs(x-mean)**3*p for x,p in probabilities.items())
    centered = target-n*mean
    require(centered**2 <= 36*n*var, "test point exceeds six standard deviations")
    sigma0,sigma1 = root_bounds(n*var)
    require(sigma0 > 0, "standard deviation too small for the checker")
    z0,z1 = sorted((centered/sigma0,centered/sigma1))
    z0,z1 = max(z0,-6),min(z1,6)
    p0,p1 = gaussian(z0)[0],gaussian(z1)[1]

    # Convert to a common integer denominator before exact convolution.
    from math import lcm
    den = lcm(*(x.denominator for x in probabilities.values()))
    require(den.bit_length() <= 480, "common probability denominator too large")
    weight = {x:int(p*den) for x,p in probabilities.items()}
    sums = {0:1}
    for _ in range(n):
        updated = Counter()
        for k,v in sums.items():
            for x,w in weight.items():
                updated[k+x] += v*w
        sums = updated
    cutoff = target-(side=="left")
    actual = Fraction(sum(v for k,v in sums.items() if k <= cutoff),den**n)
    s0,s1 = root_bounds(n*var**3)
    low = max(Fraction(0),actual-p1,p0-actual)
    high = max(abs(actual-p0),abs(actual-p1))
    return (low*s0/third,high*s1/third)


def compare(a,b):
    if a[0] > b[1]:
        return 1
    if a[1] < b[0]:
        return -1
    return 0


def display(value):
    scale = 10**15
    lower = value[0]*scale
    digits = lower.numerator//lower.denominator
    return f"{SYMBOL} ≥ {digits//scale}.{digits%scale:015d}"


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
