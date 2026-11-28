"""Exact verifier for Luca–Marques consecutive Fibonacci means."""

BASELINE = 'nonintegral mean at 3'


def fib_mod(n, modulus):
    a, b = 0, 1
    for bit in bin(n)[2:]:
        c = a * (2*b - a) % modulus
        d = (a*a + b*b) % modulus
        a, b = (c, d) if bit == "0" else (d, (c + d) % modulus)
    return a


def evaluate(data):
    n, = fields(data, "n")
    integer(n, 1, 10**300, "n")
    # F_1+...+F_m = F_(m+2)-1 with F_0=0 and F_1=1.
    misses = [m for m in range(n, n+3) if fib_mod(m+2, m) != 1 % m]
    if misses:
        return False, "nonintegral mean at " + ", ".join(map(str, misses))
    return True, f"Three integer Fibonacci means beginning at n = {n}"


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
