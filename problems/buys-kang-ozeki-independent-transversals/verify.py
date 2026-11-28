"""Exact verifier for Independent transversals at twice maximum degree."""

BASELINE = 'exactly 32 independent transversals'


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


from math import prod


def evaluate(data):
    blocks, edges = fields(data, "blocks", "edges")
    if type(blocks) is not list or not 1 <= len(blocks) <= 24:
        raise ValueError("expected 1..24 nonempty blocks")
    if any(type(block) is not list or not block for block in blocks):
        raise ValueError("each block must be a nonempty list")
    n = sum(map(len, blocks))
    integer(n, 2, 192, "number of vertices")
    flat = [integer(v, 0, n - 1, "block vertex") for block in blocks for v in block]
    if len(set(flat)) != n:
        raise ValueError("blocks must partition all vertices")
    adj = graph(n, edges)
    delta = max(m.bit_count() for m in adj)
    if any(len(block) != 2*delta for block in blocks):
        raise ValueError("each block must have exactly twice the maximum degree vertices")
    masks = [sum(1 << v for v in block) for block in blocks]
    bound = 2*delta**len(blocks)
    remaining_work = 2_000_000

    def count(choices, stop):
        nonlocal remaining_work
        if not choices:
            return 1
        remaining_work -= len(choices)
        if remaining_work < 0:
            raise ValueError("transversal count exceeds the verification budget")
        i = min(range(len(choices)), key=lambda j: choices[j].bit_count())
        rest = choices[:i] + choices[i+1:]
        total = 0
        for v in vertices(choices[i]):
            total += count([mask & ~adj[v] for mask in rest], stop - total)
            if total >= stop:
                return stop
        return total

    # Usually only the threshold matters. One more distinguishes equality.
    actual = count(masks, bound + 1)
    if actual < bound:
        return True, f"Only {actual} independent transversals, below {bound}"
    if actual == bound:
        return False, f"exactly {bound} independent transversals"
    return False, f"at least {bound+1} independent transversals"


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
