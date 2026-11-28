"""Exact verifier for Gaber restricted perfect numbers."""

BASELINE = 'restricted divisor sum 130 and twice n = 144'


from functools import cache
from math import isqrt


@cache
def prime(p):
    if p == 2:
        return True
    return p > 2 and p % 2 == 1 and all(p % d for d in range(3, isqrt(p) + 1, 2))


def factors(rows):
    if type(rows) is not list or len(rows) > 80:
        raise ValueError("expected up to 80 prime-exponent pairs")
    powers = {}
    for pair in rows:
        if type(pair) is not list or len(pair) != 2:
            raise ValueError("expected [prime, exponent]")
        p = integer(pair[0], 2, 10**9, "prime")
        e = integer(pair[1], 1, 500, "exponent")
        if p in powers or not prime(p):
            raise ValueError("prime bases must be distinct and prime")
        powers[p] = e
    if sum(p.bit_length() * e for p, e in powers.items()) > 12000:
        raise ValueError("factorization exceeds the bit limit")
    return powers


from math import prod


def evaluate(data):
    ell, rows = fields(data, "ell", "factors")
    integer(ell, 2, 500, "ell")
    powers = factors(rows)
    n = prod(p**e for p, e in powers.items())
    sigma = prod(1 + sum(p**j for j in range(ell, e + 1)) for p, e in powers.items())
    if sigma == 2*n:
        return True, f"Restricted divisor counterexample: ell = {ell}, n = {n}"
    return False, f"restricted divisor sum {sigma} and twice n = {2*n}"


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
