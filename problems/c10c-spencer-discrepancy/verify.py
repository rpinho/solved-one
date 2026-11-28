"""Check a Spencer discrepancy constant certificate using exact arithmetic."""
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

SYMBOL = 'C10c'
INEQUALITY = '≥'
DIRECTION = 1



def score(doc):
    fields(doc, "matrix")
    rows = doc["matrix"]
    require(type(rows) is list and 1 <= len(rows) <= 16, "expected a matrix of order 1 to 16")
    n = len(rows)
    require(all(type(row) is list and len(row) == n for row in rows), "matrix must be square")
    rows = [[rational(value) for value in row] for row in rows]
    require(all(abs(value) <= 1 for row in rows for value in row), "entry exceeds one in magnitude")
    from math import lcm
    denom = lcm(*(value.denominator for row in rows for value in row))
    require(denom.bit_length() <= 4096, "common denominator too large")
    rows = [[int(value * denom) for value in row] for row in rows]
    values = [sum(row) for row in rows]
    optimum = max(map(abs, values))
    previous = 0
    # Global sign reversal leaves the objective unchanged. A Gray order flips one column.
    for step in range(1, 1 << (n - 1)):
        gray = step ^ (step >> 1)
        bit = gray ^ previous
        column = bit.bit_length() - 1
        change = -2 if gray & bit else 2
        values = [value + change * row[column] for value, row in zip(values, rows)]
        optimum = min(optimum, max(map(abs, values)))
        previous = gray
    return Fraction(optimum**2, n * denom**2)


def display(value):
    return f"{SYMBOL} ≥ sqrt({value})"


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
