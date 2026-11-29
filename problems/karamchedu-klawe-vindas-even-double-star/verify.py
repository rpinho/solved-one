"""Verify a two-colouring that avoids a linked double star of the stated parity."""

ODD = False
BASELINE = "Known lower-bound colouring at the conjectured value minus one"
PATH_LIMIT = 1_000_000


def has_star(adj, path_size, large, small, budget):
    all_vertices = (1 << len(adj)) - 1
    starts = sum(1 << v for v, near in enumerate(adj) if near.bit_count() > large)
    ends = sum(1 << v for v, near in enumerate(adj) if near.bit_count() > small)

    def paths(first, last, used, length):
        budget[0] -= 1
        if budget[0] < 0:
            raise ValueError("exact path-search budget exhausted")
        if length == path_size:
            outside = all_vertices ^ used
            a = adj[first] & outside
            b = adj[last] & outside
            return (a.bit_count() >= large and b.bit_count() >= small
                    and (a | b).bit_count() >= large + small)
        options = adj[last] & ~used
        if length + 1 == path_size:
            options &= ends
        while options:
            bit = options & -options
            options ^= bit
            if paths(first, bit.bit_length() - 1, used | bit, length + 1):
                return True
        return False

    if not ends or len(adj) < path_size + large + small:
        return False
    while starts:
        bit = starts & -starts
        starts ^= bit
        first = bit.bit_length() - 1
        if paths(first, first, bit, 1):
            return True
    return False


def evaluate(data):
    large, small, p, order, red_edges = fields(data, "n", "m", "p", "order", "red_edges")
    integer(large, 2, 32, "n")
    integer(small, 2, large, "m")
    integer(p, 2, 32, "p")
    integer(order, 1, 64, "order")
    if ODD:
        bound = max(2 * large + 2 * small + 2 * p - 1, large + small + 3 * p + 1)
    else:
        bound = max(2 * large + 2 * p - 1, large + 2 * small + 3 * p - 1)
    if order not in (bound, bound - 1):
        raise ValueError("order must be the conjectured value or one less for a control")
    if type(red_edges) is not list or len(red_edges) > order * (order - 1) // 2:
        raise ValueError("expected a list of red edges of a simple graph")
    red = [0] * order
    for edge in red_edges:
        if type(edge) is not list or len(edge) != 2:
            raise ValueError("expected a pair of endpoints")
        u, v = (integer(x, 0, order - 1, "endpoint") for x in edge)
        if u == v or red[u] & (1 << v):
            raise ValueError("loop or repeated red edge")
        red[u] |= 1 << v
        red[v] |= 1 << u
    blue = [((1 << order) - 1) ^ (1 << v) ^ near for v, near in enumerate(red)]
    budget = [PATH_LIMIT]
    path_size = 2 * p + ODD
    if any(has_star(color, path_size, large, small, budget) for color in (red, blue)):
        return False, "a monochromatic linked double star exists"
    if order < bound:
        return False, BASELINE
    return True, f"Two-colouring of K_{order} avoids S_{path_size}({large},{small}) in both colours"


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
