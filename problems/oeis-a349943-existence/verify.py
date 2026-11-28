"""Exact verifier for Two fourth powers and two squares with denominator nine."""

BASELINE = '10,000,000 has a representation'


DOMAIN_MIN = 0
LIMIT = 20000000
SCALE = 9
FIRST = 9
SECOND = 1


from math import isqrt


def primes_up_to(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p*p::p] = bytes(1 + (limit - p*p) // p)
    return [p for p in range(2, limit + 1) if sieve[p]]


def sum_of_two_squares(value, primes):
    # Fermat's criterion. Zero is represented by two zeros.
    for prime in primes:
        if prime * prime > value:
            break
        parity = 0
        while value % prime == 0:
            value //= prime
            parity ^= 1
        if prime % 4 == 3 and parity:
            return False
    return value % 4 != 3


def fourth_powers(multiplier, target):
    for x in range(isqrt(isqrt(target // multiplier)) + 1):
        yield multiplier * x**4


def evaluate(data):
    n, = fields(data, "n")
    integer(n, DOMAIN_MIN, LIMIT, "n")
    target = SCALE * n
    primes = primes_up_to(isqrt(target))
    for first in fourth_powers(FIRST, target):
        for second in fourth_powers(SECOND, target - first):
            if sum_of_two_squares(target - first - second, primes):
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
