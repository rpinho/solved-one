"""Check a Lehmer’s Mahler measure constant certificate using exact arithmetic."""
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

SYMBOL = 'C40a'
INEQUALITY = '≤'
DIRECTION = -1


def trim(poly):
    while poly and not poly[-1]:
        poly.pop()
    return poly


def evaluate(poly,t):
    value = 0
    for c in reversed(poly):
        value = value*t + c
    return value


def remainder(a,b):
    out = list(a)
    while out and len(out) >= len(b):
        shift = len(out)-len(b)
        q = Fraction(out[-1],b[-1])
        for i,v in enumerate(b,shift):
            out[i] -= q*v
        trim(out)
    return out


def sturm(poly):
    chain = [poly,[i*c for i,c in enumerate(poly) if i]]
    while chain[-1]:
        new = remainder(chain[-2],chain[-1])
        if not new:
            break
        scalar = abs(new[-1])
        chain.append([-Fraction(x,scalar) for x in new])
    return chain


def variation(chain,x):
    signs = []
    for p in chain:
        y = p[-1] if x is None else evaluate(p,x)
        if y:
            signs.append(y > 0)
    return sum(a != b for a,b in zip(signs,signs[1:]))


def score(doc):
    fields(doc,"trace_polynomial")
    poly = doc["trace_polynomial"]
    require(type(poly) is list and 2 <= len(poly) <= 31, "polynomial degree out of range")
    poly = [integer(c,-10**9,10**9) for c in poly]
    require(poly[-1] == 1, "trace polynomial must be monic")
    require(evaluate(poly,-2) and evaluate(poly,2), "trace root on an endpoint")
    chain = sturm(poly)
    require(len(chain[-1]) == 1, "trace polynomial has a repeated root")
    a,b,c = variation(chain,-2),variation(chain,2),variation(chain,None)
    require(a-b == len(poly)-2 and b-c == 1, "need one root above 2 and all others in (-2,2)")
    return poly


def compare(a,b):
    if a == b:
        return 0
    # Above 2 the monic polynomials are negative below their
    # unique root and positive above it. Test both at the same rationals.
    lo = Fraction(2)
    hi = Fraction(2+max(map(abs,a+b)))
    for _ in range(1024):
        mid = (lo+hi)/2
        x,y = evaluate(a,mid),evaluate(b,mid)
        if x >= 0 >= y:
            return -1 if x or y else 0
        if y >= 0 >= x:
            return 1
        if x > 0:
            hi = mid
        else:
            lo = mid
    return 0


def display(poly):
    # Compare x+x^-1 with the trace root by the sign of the polynomial.
    scale = 10**18
    lo,hi = scale,(2+max(map(abs,poly)))*scale
    while hi-lo > 1:
        mid = (lo+hi)//2
        x = Fraction(mid,scale)
        if evaluate(poly,x+1/x) >= 0:
            hi = mid
        else:
            lo = mid
    return f"{SYMBOL} ≤ {hi//scale}.{hi%scale:018d}"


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
