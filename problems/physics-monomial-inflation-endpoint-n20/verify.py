"""Verify Monomial inflation · first zero of deceleration at n=20 using only exact arithmetic."""

INDEX = 20

from fractions import Fraction
from math import comb
import re

RATIONAL = re.compile(r"-?[0-9]{1,320}(?:/[1-9][0-9]{0,319})?")


def polynomial(values):
    require(type(values) is list and 2 <= len(values) <= 15, "expected 2 to 15 coefficients")
    require(all(type(value) is str and RATIONAL.fullmatch(value) for value in values),
            "expected bounded rational strings")
    return [Fraction(value) for value in values]


def add(a, b):
    result = [Fraction(0)] * max(len(a), len(b))
    for index, value in enumerate(a):
        result[index] += value
    for index, value in enumerate(b):
        result[index] += value
    return result


def scale(a, factor):
    return [value * factor for value in a]


def multiply(a, b):
    result = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, left in enumerate(a):
        for j, right in enumerate(b):
            result[i + j] += left * right
    return result


def derivative(a):
    return [index * a[index] for index in range(1, len(a))]


def endpoint(a):
    result = Fraction(0)
    for value in reversed(a):
        result = result / 2 + value
    return result


def positive_on_interval(poly, description):
    # Bernstein basis on z ∈ [0, 1/2]. Its functions are nonnegative and sum to 1.
    if not poly:
        raise ValueError(description)
    degree = len(poly) - 1
    scaled = [coefficient / 2**k for k, coefficient in enumerate(poly)]
    for i in range(degree + 1):
        coefficient = sum(scaled[k] * Fraction(comb(i, k), comb(degree, k)) for k in range(i + 1))
        require(coefficient > 0, description)


def barrier(obj, sign):
    require(type(obj) is dict and set(obj) == {"P", "Q"}, "expected P and Q")
    p, q = polynomial(obj["P"]), polynomial(obj["Q"])
    require(p[0] == q[0] == 1 and p[1] - q[1] == Fraction(1, INDEX), "incorrect origin expansion")
    positive_on_interval(q, "denominator positivity unproved")
    difference = add(p, scale(q, -1))
    positive_on_interval(difference[1:], "barrier does not certify f > 1")

    # Differential residual after multiplication by Q³. It has the sign of
    # the barrier derivative minus the differential equation's right side.
    pq = multiply(p, q)
    derivative_num = add(multiply(derivative(p), q), scale(multiply(p, derivative(q)), -1))
    b = add(pq, [Fraction(0), *scale(derivative_num, 2)])
    left = multiply([Fraction(1), Fraction(1)], multiply(difference, b))
    right = [Fraction(0), *multiply(pq, add(scale(p, Fraction(INDEX + 1, INDEX)), scale(q, -1)))]
    residual = add(left, scale(right, -1))
    first = next((i for i, coefficient in enumerate(residual) if coefficient), len(residual))
    positive_on_interval(scale(residual[first:], sign), "differential residual sign unproved")
    return endpoint(p) / endpoint(q)


def score(doc):
    require(type(doc) is dict and set(doc) == {"lower", "upper"}, "expected lower and upper barriers")
    lower, upper = barrier(doc["lower"], -1), barrier(doc["upper"], 1)
    require(lower < upper, "barriers are out of order")
    return upper - lower


def better(candidate, incumbent):
    return candidate < incumbent


def display(width):
    scale_factor = 10**40
    units = -(-width.numerator * scale_factor // width.denominator)
    whole, fractional = divmod(units, scale_factor)
    return f"endpoint interval width ≤ {whole}.{fractional:040d}"


import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def require(condition, message):
    if not condition:
        raise ValueError(message)


def object_from_pairs(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "duplicate JSON key")
        result[key] = value
    return result


def read(path):
    require(path.is_file() and path.stat().st_size <= 2_000_000, "expected a file of at most 2 MB")
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=object_from_pairs)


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
            if not better(candidate, incumbent):
                print("No improvement: the certificate is not strictly better")
                return 1
        print(json.dumps({"value": display(candidate)}, ensure_ascii=False))
        return 0
    except (OSError, ValueError, ArithmeticError, RecursionError) as exc:
        print(f"Invalid certificate: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
