"""Exact verifier for Alsinai–Ahmed Hamiltonian detour bound."""

BASELINE = 'detour different-distance set of size 3; conjectured bound 3'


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


def distances(adj, start):
    n = len(adj)
    full = (1 << n) - 1
    first = 1 << start
    ends = [0] * (full + 1)
    ends[first] = first
    longest = [0] * n
    for mask in range(first, full + 1):
        if not ends[mask]:
            continue
        length = mask.bit_count() - 1
        for end in vertices(ends[mask]):
            longest[end] = max(longest[end], length)
            for v in vertices(adj[end] & ~mask):
                bit = 1 << v
                ends[mask | bit] |= bit
    return longest


def evaluate(data):
    n, edges, cycle, group = fields(data, "n", "edges", "cycle", "set")
    integer(n, 5, 16, "n")
    adj = graph(n, edges)
    if type(cycle) is not list or len(cycle) != n:
        raise ValueError("expected a Hamiltonian cycle using every vertex")
    cycle = [integer(v, 0, n - 1, "cycle vertex") for v in cycle]
    if len(set(cycle)) != n or any(not adj[u] & (1 << v)
                                   for u, v in zip(cycle, cycle[1:] + cycle[:1])):
        raise ValueError("invalid Hamiltonian cycle")
    if type(group) is not list or not 1 <= len(group) < n:
        raise ValueError("expected a nonempty proper set")
    group = [integer(v, 0, n - 1, "set vertex") for v in group]
    if len(set(group)) != len(group):
        raise ValueError("repeated set vertex")

    bound = max(2, n // 3)
    for w in sorted(set(range(n)) - set(group)):
        longest = distances(adj, w)
        if len({longest[v] for v in group}) != len(group):
            return False, "two vertices have equal detour distance from outside the set"
    if len(group) > bound:
        return True, f"Order {n} has a detour different-distance set of size {len(group)} > {bound}"
    return False, f"detour different-distance set of size {len(group)}; conjectured bound {bound}"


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
