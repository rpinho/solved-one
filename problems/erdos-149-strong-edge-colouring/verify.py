"""Exact verifier for Erdős #149, strong edge colouring."""

BASELINE = 'maximum degree 4, strong chromatic index 20'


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


def conflicts(edges, adj):
    result = [0] * len(edges)
    for i, (u, v) in enumerate(edges):
        touch = adj[u] | adj[v] | (1 << u) | (1 << v)
        for j in range(i):
            x, y = edges[j]
            if touch & ((1 << x) | (1 << y)):
                result[i] |= 1 << j
                result[j] |= 1 << i
    return result


def colourable(adj, palette):
    full = (1 << len(adj)) - 1
    colours = [0] * len(adj)
    work = 0

    def visit(uncoloured, used):
        nonlocal work
        if not uncoloured:
            return True
        work += uncoloured.bit_count()
        if work > 1_000_000:
            raise ValueError("colouring search exceeds the verification budget")
        best_key = (-1, -1)
        for v in vertices(uncoloured):
            seen = 0
            for w in vertices(adj[v] & ~uncoloured):
                seen |= colours[w]
            key = (seen.bit_count(), adj[v].bit_count())
            if key > best_key:
                best_key, vertex, blocked = key, v, seen
        available = ((1 << min(used + 1, palette)) - 1) & ~blocked
        for c in vertices(available):
            colours[vertex] = 1 << c
            if visit(uncoloured ^ (1 << vertex), max(used, c + 1)):
                return True
        colours[vertex] = 0
        return False

    return visit(full, 0)


def evaluate(data):
    n, edges = fields(data, "n", "edges")
    integer(n, 1, 80, "n")
    adj = graph(n, edges)
    if len(edges) > 100:
        raise ValueError("expected at most 100 edges")
    delta = max(m.bit_count() for m in adj)
    palette = 5 * delta**2 // 4
    square = conflicts(edges, adj)
    if edges and all(neighbours.bit_count() == len(edges) - 1 for neighbours in square):
        index = len(edges)
        if index <= palette:
            return False, f"maximum degree {delta}, strong chromatic index {index}"
    if colourable(square, palette):
        return False, f"a strong {palette}-colouring exists"
    return True, f"Graph with maximum degree {delta} has no strong {palette}-colouring"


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
