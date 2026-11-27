"""Exhaustively check nonexistence of a rich-neighbour five-edge-colouring."""
import argparse
from itertools import combinations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def adjacency(n, edges):
    if type(n) is not int or not 1 <= n <= 128 or type(edges) is not list:
        raise ValueError("expected a vertex count in 1..128 and an edge list")
    incidence = [set() for _ in range(n)]
    for i, edge in enumerate(edges):
        if (type(edge) is not list or len(edge) != 2
                or any(type(v) is not int or not 0 <= v < n for v in edge)
                or edge[0] == edge[1]):
            raise ValueError("invalid endpoint or loop")
        for v in edge:
            incidence[v].add(i)
            if len(incidence[v]) > 3:
                raise ValueError("degree exceeds three")
    seen = {0}
    queue = [0]
    for v in queue:
        for i in incidence[v]:
            for w in edges[i]:
                if w not in seen:
                    seen.add(w)
                    queue.append(w)
    if len(seen) != n:
        raise ValueError("graph must be connected")
    return [sorted((incidence[u] | incidence[v]) - {i}) for i, (u, v) in enumerate(edges)]


def is_colouring(around, colours, palette):
    if type(colours) is not list or len(colours) != len(around) or any(
        type(c) is not int or not 0 <= c < palette for c in colours
    ):
        return False
    if any(colours[i] == colours[j] for i, ns in enumerate(around) for j in ns):
        return False
    rich = [len(ns) == len({colours[j] for j in ns}) for ns in around]
    return all(not ns or any(rich[j] for j in ns) for ns in around)


def colouring(around, palette):
    order = sorted(range(len(around)), key=lambda i: -len(around[i]))
    colours = [-1] * len(order)
    # Each pair in an edge's neighbourhood must differ for it to be rich.
    pairs = [list(combinations(ns, 2)) for ns in around]
    affected = [[] for _ in order]
    for edge, constraints in enumerate(pairs):
        for a, b in constraints:
            affected[a].append((b, edge))
            affected[b].append((a, edge))
    blockers = [0] * len(order)

    def visit(position, used):
        if position == len(order):
            return colours.copy()
        edge = order[position]
        unavailable = {colours[j] for j in around[edge]}
        for colour in range(min(used + 1, palette)):
            if colour in unavailable:
                continue
            colours[edge] = colour
            blocked = [target for neighbour, target in affected[edge] if colours[neighbour] == colour]
            for target in blocked:
                blockers[target] += 1
            # Assigned equal colours cannot become distinct later in this branch.
            if all(
                any(blockers[j] == 0 for j in around[i])
                for target in blocked for i in around[target]
            ):
                result = visit(position + 1, max(used, colour + 1))
                if result is not None:
                    return result
            for target in blocked:
                blockers[target] -= 1
            colours[edge] = -1
        return None

    return visit(0, 0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--baseline", action="store_true")
    args = parser.parse_args()
    try:
        data = json.loads(args.file.read_text())
        if type(data) is not dict or set(data) not in ({"n", "edges"}, {"n", "edges", "colours"}):
            raise ValueError("expected n and edges (optional colours for a known colourable graph)")
        n, edges = data["n"], data["edges"]
        around = adjacency(n, edges)
        if n == 4 and len({tuple(sorted(e)) for e in edges}) == 6:
            raise ValueError("K4 is excluded by the conjecture")
        if "colours" in data:
            if not is_colouring(around, data["colours"], 5):
                raise ValueError("opening control's colouring is invalid")
            if not args.baseline:
                print("No improvement: a five-colouring is supplied")
                return 1
            print(json.dumps({"value": "example has a rich-neighbour five-colouring"}))
            return 0
        found = colouring(around, 5)
        if found is not None:
            if not is_colouring(around, found, 5):
                raise RuntimeError("internal colouring check failed")
            print("No improvement: a five-colouring exists")
            return 1
        record = json.loads((ROOT / "best" / "record.json").read_text())
        if not args.baseline and record.get("settled"):
            print("No improvement: a counterexample is already recorded")
            return 1
        print(json.dumps({"value": f"Counterexample on {n} vertices", "settled": True}))
        return 0
    except (ValueError, OSError) as exc:
        print(f"Invalid graph: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
