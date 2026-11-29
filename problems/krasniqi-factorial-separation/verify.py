"""Verify a perfect power at distance at most n from n factorial."""

from math import factorial
import re

BASELINE = "The exact gap is 1904, larger than n"


def evaluate(data):
    n, base_hex, k = fields(data, "n", "base_hex", "k")
    integer(n, 8, 500_000, "n")
    integer(k, 2, n * n.bit_length() + 1, "k")
    if (type(base_hex) is not str or not 1 <= len(base_hex) <= 600_000
            or not re.fullmatch(r"[1-9a-f][0-9a-f]*", base_hex)):
        raise ValueError("expected a positive base in lowercase hexadecimal")
    base = int(base_hex, 16)
    if base < 2:
        raise ValueError("base must be at least two")
    target = factorial(n)
    if (base.bit_length() - 1) * k >= (target + n).bit_length():
        return False, "the perfect power exceeds n factorial plus n"
    gap = abs(target - base**k)
    if gap > n:
        if gap.bit_length() > 3000:
            return False, "the exact gap is larger than n"
        return False, f"The exact gap is {gap}, larger than n"
    return True, f"Factorial gap {gap} at n={n}, exponent k={k}"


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
