"""Exact verifier for Zhao–Ge antichain shadow."""

BASELINE = '10 sets, 10 shadow sets; the shadow inequality holds for this family'


def graph(n, edges):
    if type(edges) is not list or len(edges) > n * (n - 1) // 2:
        raise ValueError("expected a simple graph edge list")
    adj = [0] * n
    for edge in edges:
        if type(edge) is not list or len(edge) != 2:
            raise ValueError("expected a pair of endpoints")
        u, v = (integer(w, 0, n - 1, "endpoint") for w in edge)
        if u == v or adj[u] & (1 << v):
            raise ValueError("loop or repeated edge")
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    return adj


def vertices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


from itertools import combinations
from math import comb


def evaluate(data):
    n, d, family = fields(data, "n", "d", "family")
    integer(n, 2, 256, "n")
    integer(d, 1, n - 1, "d")
    if type(family) is not list or not 1 <= len(family) <= 2500:
        raise ValueError("family must contain 1..2500 sets")
    full = (1 << n) - 1
    members = sorted(integer(m, 1, full, "set mask") for m in family)
    if len(set(members)) != len(members):
        raise ValueError("repeated set")
    if min(m.bit_count() for m in members) <= d:
        raise ValueError("all sets must have size at least d+1")
    for i, member in enumerate(members):
        # A proper bitwise subset has smaller numerical value.
        if any(other & member == other for other in members[:i]):
            raise ValueError("family is not an antichain")

    sizes = {m.bit_count() for m in members}
    if sum(comb(m.bit_count(), d) + comb(m.bit_count(), d + 1) for m in members) > 500_000:
        raise ValueError("requested shadows exceed the verification budget")
    shadow, possible_shattered = set(), set()
    for member in members:
        bits = [1 << v for v in vertices(member)]
        shadow.update(map(sum, combinations(bits, d)))
        possible_shattered.update(map(sum, combinations(bits, d + 1)))
    if len(possible_shattered) * len(members) > 5_000_000:
        raise ValueError("requested VC traces exceed the verification budget")
    if any(len({member & test for member in members}) == 1 << (d + 1)
           for test in possible_shattered):
        raise ValueError("VC dimension exceeds d")

    union = 0
    for member in members:
        union |= member
    r = members[0].bit_count()
    # A distinct r-uniform family on the union is full iff its size is
    # the number of r-subsets of that union.
    designated = len(sizes) == 1 and union.bit_count() == r + d and len(members) == comb(r + d, r)
    observed = len(members) == len(shadow)
    summary = f"{len(members)} sets, {len(shadow)} shadow sets"
    if len(members) > len(shadow) or observed != designated:
        return True, f"Counterexample for d = {d}: {summary}"
    return False, f"{summary}; the shadow inequality holds for this family"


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
