"""Check a Marton’s polynomial Freiman–Ruzsa exponent certificate using exact arithmetic."""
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

SYMBOL = 'C18a'
INEQUALITY = '≥'
DIRECTION = 1


def log_bounds(x, bits=128):
    """Return scaled integer bounds on ln(x) for rational x >= 1.

    Reduce to [1,2], then sum the odd atanh series at (x-1)/(x+1).
    Rounding every term to a fixed binary scale costs one unit per term.
    The remaining tail is at most (9/4)*3**(-(2*n+1)).
    """
    x = Fraction(x)
    require(x >= 1, "logarithm argument is below one")
    scale = 1 << bits
    power = x.numerator.bit_length() - x.denominator.bit_length()
    if x < (1 << power):
        power -= 1
    y = x / (1 << power)
    terms = bits // 3 + 5

    def series(z):
        # Propagate a fixed-point enclosure for successive odd powers.
        p = z * scale
        low = p.numerator // p.denominator
        high = -(-p.numerator // p.denominator)
        factor = z*z
        a, b = factor.numerator, factor.denominator
        lower = upper = 0
        for i in range(terms):
            divisor = 2*i + 1
            lower += (2*low) // divisor
            upper += -(-2*high // divisor)
            low = low*a // b
            high = -(-high*a // b)
        return lower, upper + 3*high

    lower, upper = series((y-1)/(y+1))
    if power:
        l2, u2 = series(Fraction(1, 3))
        lower += power*l2
        upper += power*u2
    return lower, upper


def entropy(x):
    if x in (0,1):
        return Fraction(0),Fraction(0)
    x0,x1 = log_bounds(1/x,160)
    y0,y1 = log_bounds(1/(1-x),160)
    return x*x0+(1-x)*y0,x*x1+(1-x)*y1


def score(doc):
    fields(doc,"radius_fraction")
    a = rational(doc["radius_fraction"])
    require(0 < a < Fraction(1,2), "radius fraction must lie in (0,1/2)")
    h0,h1 = entropy(a)
    k0,k1 = entropy(min(2*a,Fraction(1,2)))
    ln2_lo,ln2_hi = log_bounds(2,160)
    c0,c1 = k0-h1,k1-h0
    require(c0 > 0, "doubling exponent cannot be certified positive")
    frac0,frac1 = 1-h1/ln2_lo,1-h0/ln2_hi
    require(frac0 > 0, "remaining coordinate fraction cannot be certified positive")
    t0,_ = entropy(min(a/frac1,Fraction(1,2)))
    _,t1 = entropy(min(a/frac0,Fraction(1,2)))
    return frac0*t0/c1,frac1*t1/c0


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
