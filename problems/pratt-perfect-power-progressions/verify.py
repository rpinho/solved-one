"""Exact verifier for Pratt perfect powers in signed progressions."""

BASELINE = 'the product is a power in a stated exception'


from math import gcd, isqrt, prod


def evaluate(data):
    n, d, k, ell, y = fields(data, "n", "d", "k", "ell", "y")
    integer(n, -10**30, 10**30, "n")
    integer(d, 1, 10**30, "d")
    integer(k, 4, 2000, "k")
    integer(ell, 2, 250000, "ell")
    if not n or type(y) is not int or not y or gcd(n, d) != 1:
        raise ValueError("n and y must be nonzero integers and gcd(n,d) must be one")
    value = prod(n + i*d for i in range(k))
    if not value or ell * (abs(y).bit_length() - 1) >= abs(value).bit_length() or value != y**ell:
        raise ValueError("the nonzero product does not equal y^ell")
    if ((k, ell, n, d) in {(4, 3, -9, 5), (4, 3, -6, 5)}
            or (ell == 2 and d == 2 and (k % 4 == 0 and n == 1 - k
                                        or k % 2 and isqrt(k)**2 == k and n == 2 - k))):
        return False, "the product is a power in a stated exception"
    return True, f"Unlisted power progression with n = {n}, d = {d}, k = {k}, ell = {ell}"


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
