"""Verify k_1 = 17 by excluding (1,2^16) packing edge-colourings."""

BASELINE = "A packing with one matching and at most sixteen induced matchings exists"
WORK_LIMIT = 1_000_000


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


def colourable(adjacent, square, strong_limit):
    groups = [0] * (1 + strong_limit)
    blocked_by_degree = [a.bit_count() for a in square]
    work = 0

    def visit(uncoloured, strong_used):
        nonlocal work
        if not uncoloured:
            return True
        work += uncoloured.bit_count()
        if work > WORK_LIMIT:
            raise ValueError("exact colouring search budget exhausted")
        best = None
        for edge in vertices(uncoloured):
            options = []
            if groups[0] & adjacent[edge] == 0:
                options.append(0)
            # Strong colours are interchangeable. Try one representative unused colour.
            options.extend(c for c in range(1, min(strong_used + 1, strong_limit) + 1)
                           if groups[c] & square[edge] == 0)
            if not options:
                return False
            key = (len(options), -blocked_by_degree[edge])
            if best is None or key < best[0]:
                best = key, edge, options
        _, edge, options = best
        bit = 1 << edge
        for colour in options:
            groups[colour] |= bit
            if visit(uncoloured ^ bit, max(strong_used, colour)):
                return True
            groups[colour] ^= bit
        return False

    return visit((1 << len(square)) - 1, 0)


def evaluate(data):
    n, edges = fields(data, "n", "edges")
    integer(n, 1, 48, "n")
    adj = graph(n, edges)
    if len(edges) > 72 or max(mask.bit_count() for mask in adj) > 4:
        raise ValueError("expected maximum degree at most four and at most 72 edges")
    adjacent = [0] * len(edges)
    for i, e in enumerate(edges):
        for j, earlier in enumerate(edges[:i]):
            if any(v in earlier for v in e):
                adjacent[i] |= 1 << j
                adjacent[j] |= 1 << i
    if colourable(adjacent, conflicts(edges, adj), 16):
        return False, BASELINE
    return True, "k_1 = 17 by exact infeasibility of a (1,2^16) packing and the published upper bound"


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
