"""Exact verifier for Rossi adjacent permutohedron ranks."""

BASELINE = '6 selected and 6 neighbours'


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


from functools import cache
from math import comb, factorial, prod


def rank_size(n, blocks):
    return sum((-1)**(blocks - i) * comb(blocks, i) * i**n for i in range(1, blocks + 1))


def evaluate(data):
    n, j, masks = fields(data, "n", "j", "small_side_bar_masks")
    integer(n, 2, 256, "n")
    integer(j, 1, n - 1, "j")
    if type(masks) is not list or not 1 <= len(masks) <= 20000:
        raise ValueError("expected 1..20000 distinct small-side bar masks")

    full = (1 << (n - 1)) - 1
    lower = rank_size(n, j)
    upper = rank_size(n, j + 1)
    merge = lower > upper
    needed = j - 1 + merge
    masks = [integer(mask, 0, full, "bar mask") for mask in masks]
    if len(set(masks)) != len(masks) or any(m.bit_count() != needed for m in masks):
        raise ValueError("repeated mask or mask on the wrong rank")
    degree = needed if merge else n - 1 - needed
    if len(masks) * degree * (needed + 2) > 3_000_000:
        raise ValueError("requested cut exceeds the verification budget")

    hood = {mask ^ (1 << bit) for mask in masks
            for bit in vertices(mask if merge else full ^ mask)}
    small_factorials = [factorial(i) for i in range(n + 1)]

    @cache
    def weight(mask):
        bars = [0] + [v + 1 for v in vertices(mask)] + [n]
        return small_factorials[n] // prod(small_factorials[b - a] for a, b in zip(bars, bars[1:]))

    selected = sum(map(weight, masks))
    neighbours = sum(map(weight, hood))
    comparison = f"{selected:,} selected and {neighbours:,} neighbours"
    if selected > neighbours:
        return True, f"Hall counterexample at n = {n}, j = {j}: {comparison}"
    return False, comparison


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
