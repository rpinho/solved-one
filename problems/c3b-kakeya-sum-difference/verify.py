"""Check a Kakeya-type sum-difference exponent certificate using exact arithmetic."""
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

SYMBOL = 'C3b'
INEQUALITY = '≥'
DIRECTION = 1

DENOMINATORS = 3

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
from collections import Counter


def score(doc):
    fields(doc, "laws")
    laws = doc["laws"]
    require(type(laws) is list and 1 <= len(laws) <= 8, "law count out of range")
    marginals = [[],[],[],[],[]]
    for law in laws:
        fields(law, "multiplicity", "atoms")
        multiplicity = integer(law["multiplicity"],1,10**25)
        atoms = law["atoms"]
        require(type(atoms) is list and 2 <= len(atoms) <= 200, "atom count out of range")
        forms = [Counter() for _ in marginals]
        seen = set()
        total = 0
        for atom in atoms:
            require(type(atom) is list and len(atom) == 3, "expected x, y, weight")
            x,y,p = atom
            x = integer(x,-10**9,10**9)
            y = integer(y,-10**9,10**9)
            p = rational(p)
            require(p > 0, "weight must be positive")
            require((x,y) not in seen, "duplicate atom")
            seen.add((x,y))
            total += p
            for form,key in zip(forms,(x,y,x+y,x+2*y,x-y)):
                form[key] += p
        require(total == 1, "weights must sum to one")
        for target, form in zip(marginals, forms):
            target.extend((multiplicity*p, 1/p) for p in form.values())

    def entropy(terms):
        lo = hi = 0
        for p, arg in terms:
            a,b = log_bounds(arg,160)
            lo += (p*a).numerator // (p*a).denominator
            hi += -(-(p*b).numerator // (p*b).denominator)
        return lo,hi

    bounds = [entropy(terms) for terms in marginals]
    inputs = bounds[:DENOMINATORS]
    low,high = max(x[0] for x in inputs), max(x[1] for x in inputs)
    require(low > 0, "denominator entropy cannot be certified positive")
    return Fraction(bounds[-1][0],high), Fraction(bounds[-1][1],low)


def compare(a,b):
    if a[0] > b[1]:
        return 1
    if a[1] < b[0]:
        return -1
    return 0


def display(value):
    numerator = value[0] * 10**21
    digits = numerator.numerator // numerator.denominator
    return f"{SYMBOL} ≥ {digits//10**21}.{digits%10**21:021d}"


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
