"""Exact verifier for Erdős #7, distinct odd covering systems."""

BASELINE = 'an uncovered residue exists'


from math import gcd


def first_prime_factor(n):
    for d in range(3, n + 1, 2):
        if d*d > n:
            return n
        if n % d == 0:
            return d
    return n


def covers(classes):
    budget = 1_000_000

    def recurse(current):
        nonlocal budget
        if any(m == 1 for m, _ in current):
            return True
        # Round each density upward. A sum below 1 proves a gap.
        scale = 10**15
        if sum((scale + m - 1) // m for m, _ in current) < scale:
            return False
        prime = first_prime_factor(min(m for m, _ in current))
        budget -= prime * (1 + len(current))
        if budget < 0:
            raise ValueError("residue coverage exceeds the verification budget")
        for r in range(prime):
            reduced = set()
            for m, a in current:
                if gcd(m, prime) == 1:
                    reduced.add((m, (a - r) * pow(prime, -1, m) % m))
                elif a % prime == r:
                    reduced.add((m // prime, (a - r) // prime))
            if not recurse(reduced):
                return False
        return True

    return recurse(classes)


def evaluate(data):
    rows, = fields(data, "classes")
    if type(rows) is not list or not 1 <= len(rows) <= 5000:
        raise ValueError("classes must contain 1..5000 residue pairs")
    moduli = set()
    classes = []
    for row in rows:
        if type(row) is not list or len(row) != 2:
            raise ValueError("expected [residue, modulus]")
        a, m = row
        integer(m, 3, 10**12, "modulus")
        integer(a, 0, m - 1, "residue")
        if m % 2 == 0 or m in moduli:
            raise ValueError("moduli must be odd and distinct")
        moduli.add(m)
        classes.append((m, a))
    if covers(classes):
        return True, f"Odd distinct covering system with {len(classes)} moduli"
    return False, "an uncovered residue exists"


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
