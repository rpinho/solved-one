"""Check a signed autoconvolution constant certificate using exact arithmetic."""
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

SYMBOL = 'C1d'
INEQUALITY = '≤'
DIRECTION = -1


def weights(doc, field="heights"):
    fields(doc, field)
    data = doc[field]
    require(type(data) is list and 2 <= len(data) <= 120_000, "expected 2 to 120,000 heights")
    return [integer(v, -(1 << 60), 1 << 60) for v in data]


def convolution(a, b):
    """Encode a nonnegative integer polynomial in base 256**width."""
    count = len(a) + len(b) - 1
    limit = min(len(a), len(b)) * max(a)*max(b)
    width = max(1, (limit.bit_length()+7)//8)
    x = int.from_bytes(b"".join(v.to_bytes(width, "little") for v in a), "little")
    y = x if a is b else int.from_bytes(b"".join(v.to_bytes(width, "little") for v in b), "little")
    raw = (x*y).to_bytes(width*count, "little")
    for i in range(0, len(raw), width):
        yield int.from_bytes(raw[i:i+width], "little")


def display(value):
    # Round an upper bound up to 18 decimal places with integer division.
    scale = 10**18
    digits = -(-(value*scale).numerator // (value*scale).denominator)
    return f"{SYMBOL} ≤ {digits//scale}.{digits%scale:018d}"


def score(doc):
    v = weights(doc)
    total = sum(v)
    require(total != 0, "zero integral")
    n = len(v)
    shift = max(0,-min(v))
    shifted = [x+shift for x in v]
    running = length = maximum = 0
    for k, value in enumerate(convolution(shifted,shifted)):
        if k < n:
            running += v[k]
            length += 1
        else:
            running -= v[k-n]
            length -= 1
        coefficient = value - 2*shift*running - length*shift**2
        maximum = max(maximum, abs(coefficient))
    return Fraction(2*n*maximum, total**2)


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
