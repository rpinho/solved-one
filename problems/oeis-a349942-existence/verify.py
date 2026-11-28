"""Exact verifier for Two fourth powers and two squares with denominator 25."""

BASELINE = '10,000,000 has a representation'


DOMAIN_MIN = 0
LIMIT = 12000000
SCALE = 25
ENUMERATE = (('poly', (0, 0, 0, 0, 25), 0), ('poly', (0, 0, 25), 0), ('poly', (0, 0, 0, 0, 1), 0))
LAST = ((1, 0, 0),)


from itertools import count
from math import isqrt


def polynomial(coefficients, x):
    value = 0
    for coefficient in reversed(coefficients):
        value = value * x + coefficient
    return value


def terms(spec, limit):
    kind, parameters, start = spec
    if kind == "power":
        base, factor = parameters
        term = factor * base ** start
        while term <= limit:
            yield term
            term *= base
        return

    # Each configured polynomial is nonnegative and increasing on each
    # of these branches. Signed terms begin at zero or exclude it.
    if kind in ("signed", "nonzero"):
        if kind == "signed":
            yield 0
        branches = (count(1), count(-1, -1))
    else:
        branches = (count(start),)
    for branch in branches:
        for x in branch:
            value = polynomial(parameters, x)
            if value > limit:
                break
            yield value


def quadratic_value(value, spec):
    a, b, start = spec
    discriminant = b * b + 4 * a * value
    root = isqrt(discriminant)
    if root * root != discriminant:
        return False
    return any(t % (2 * a) == 0 and (start is None or t // (2 * a) >= start)
               for t in (root - b, -root - b))


def represented(n):
    target = SCALE * n
    # Reserve the quadratic term and exhaust all remaining summands.
    partials = [sorted(set(terms(spec, target))) for spec in ENUMERATE]
    partials.sort(key=len)

    def search(position, remaining):
        if position == len(partials):
            return any(quadratic_value(remaining, spec) for spec in LAST)
        for term in partials[position]:
            if term > remaining:
                break
            if search(position + 1, remaining - term):
                return True
        return False

    return search(0, target)


def evaluate(data):
    n, = fields(data, "n")
    integer(n, DOMAIN_MIN, LIMIT, "n")
    if represented(n):
        return False, f"{n:,} has a representation"
    return True, f"Counterexample at n = {n:,}"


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
            print(json.dumps({"value": record["value"], "checked": detail}))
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
