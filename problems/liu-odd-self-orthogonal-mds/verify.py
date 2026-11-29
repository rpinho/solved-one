"""Verify a Euclidean self-orthogonal MDS code contradicting Liu's Conjecture 2."""

from itertools import combinations
from math import comb, isqrt

BASELINE = "Self-orthogonal generator matrix has a singular maximal minor"


def field_tables(p, modulus):
    degree = len(modulus) - 1
    q = p ** degree
    digits = [tuple(a // p**j % p for j in range(degree)) for a in range(q)]

    def encode(terms):
        return sum((c % p) * p**j for j, c in enumerate(terms[:degree]))

    def product(a, b):
        terms = [0] * (2 * degree - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                terms[i + j] += x * y
        for i in range(len(terms) - 1, degree - 1, -1):
            coefficient = terms[i] % p
            for j, c in enumerate(modulus[:-1]):
                terms[i - degree + j] -= coefficient * c
        return encode(terms)

    plus = [[encode([x + y for x, y in zip(a, b)]) for b in digits] for a in digits]
    times = [[product(a, b) for b in digits] for a in digits]
    if any(1 not in row for row in times[1:]):
        raise ValueError("modulus is reducible")
    inverse = [0] + [row.index(1) for row in times[1:]]
    minus = [row.index(0) for row in plus]
    return plus, times, inverse, minus


def nonsingular(matrix, plus, times, inverse, minus):
    for col in range(len(matrix)):
        pivot = next((r for r in range(col, len(matrix)) if matrix[r][col]), None)
        if pivot is None:
            return False
        matrix[col], matrix[pivot] = matrix[pivot], matrix[col]
        pivot_row = matrix[col]
        for row in matrix[col + 1:]:
            if row[col] == 0:
                continue
            factor = minus[times[row[col]][inverse[pivot_row[col]]]]
            for j in range(col + 1, len(matrix)):
                row[j] = plus[row[j]][times[factor][pivot_row[j]]]
    return True


def evaluate(data):
    p, modulus, generator = fields(data, "prime", "modulus", "generator")
    integer(p, 3, 17, "prime")
    if p % 2 == 0 or any(p % d == 0 for d in range(2, isqrt(p) + 1)):
        raise ValueError("characteristic must be an odd prime")
    if type(modulus) is not list or not 2 <= len(modulus) <= 3:
        raise ValueError("expected a degree-one or degree-two monic modulus")
    modulus = [integer(v, 0, p - 1, "modulus coefficient") for v in modulus]
    if modulus[-1] != 1:
        raise ValueError("modulus must be monic")
    q = p ** (len(modulus) - 1)
    n, k = q + 1, (q - 1) // 2
    if q > 17 or comb(n, k) > 50_000:
        raise ValueError("exact minor budget exceeded")
    if type(generator) is not list or len(generator) != k:
        raise ValueError(f"expected {k} generator rows")
    matrix = []
    for row in generator:
        if type(row) is not list or len(row) != n:
            raise ValueError(f"expected {n} columns")
        matrix.append([integer(v, 0, q - 1, "field element") for v in row])
    plus, times, inverse, minus = field_tables(p, modulus)
    for i, a in enumerate(matrix):
        for b in matrix[i:]:
            dot = 0
            for x, y in zip(a, b):
                dot = plus[dot][times[x][y]]
            if dot != 0:
                return False, "Euclidean Gram matrix is nonzero"
    for cols in combinations(range(n), k):
        minor = [[row[j] for j in cols] for row in matrix]
        if not nonsingular(minor, plus, times, inverse, minus):
            return False, BASELINE
    return True, f"Euclidean self-orthogonal [{n},{k}] MDS code over GF({q})"


import argparse
import json
from pathlib import Path


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def fields(data, *keys):
    if type(data) is not dict or set(data) != set(keys):
        raise ValueError("expected exactly these keys: " + ", ".join(keys))
    return [data[key] for key in keys]


def integer(value, lo, hi, label):
    if type(value) is not int or not lo <= value <= hi:
        raise ValueError(f"{label} must be an integer in {lo}..{hi}")
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", action="store_true")
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    best = Path(__file__).resolve().parent / "best"
    try:
        if args.file.stat().st_size > 2_000_000:
            raise ValueError("file exceeds 2 MB")
        data = json.loads(args.file.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)
        record = json.loads((best / "record.json").read_text(encoding="utf-8"))
        settles, detail = evaluate(data)
        if args.baseline:
            active = json.loads((best / record["active"]).read_text(encoding="utf-8"))
            settled = record.get("settled", False)
            expected = record["value"] if settled else BASELINE
            if data != active or settles != settled or detail != expected:
                raise ValueError("current certificate disagrees with its checked result")
            print(json.dumps({"value": detail, "checked": detail}))
            return 0
        if not settles:
            print(f"No improvement: {detail}")
            return 1
        if record.get("settled", False):
            print("No improvement: a resolution is already recorded")
            return 1
        print(json.dumps({"value": detail, "settled": True}))
        return 0
    except (ValueError, OSError, RecursionError) as exc:
        print(f"Invalid certificate: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
