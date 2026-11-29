"""Check a planar open-neighborhood unique-maximum lower-bound certificate."""
from collections import deque
from itertools import combinations
import argparse
import json
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def spherical_rotation(rot):
    require(type(rot) is list and 2 <= len(rot) <= 2000, "graph order")
    darts = {}
    for v, circle in enumerate(rot):
        require(type(circle) is list and circle and all(type(u) is int and 0 <= u < len(rot) and u != v for u in circle), "invalid neighbor")
        require(len(set(circle)) == len(circle), "repeated neighbor")
        darts.update({(v,u): (v,w) for u,w in zip(circle, circle[1:] + circle[:1])})
    remain = set(darts)
    require(all((u,v) in darts for v,u in remain), "missing reciprocal edge")
    discovered = {0}
    queue = deque([0])
    while queue:
        for w in rot[queue.popleft()]:
            if w not in discovered:
                discovered.add(w)
                queue.append(w)
    require(len(discovered) == len(rot), "disconnected rotation")
    faces = 0
    while remain:
        start = next(iter(remain))
        current = start
        while current in remain:
            remain.remove(current)
            v,u = current
            current = darts[u,v]
        require(current == start, "nonclosing face")
        faces += 1
    edges = len(darts) // 2
    require(len(rot) - edges + faces == 2, "non-spherical rotation")
    return edges, faces


def cnf(rot, colors):
    """Exactly one color per vertex and exactly one maximum per neighborhood."""
    last = len(rot)*colors
    clauses = []
    variables = [list(range(1+v*colors,1+(v+1)*colors)) for v in range(len(rot))]
    for row in variables:
        clauses += [tuple(row)]
        clauses += [(-a,-b) for a,b in combinations(row,2)]
    for neighbors in rot:
        columns = list(zip(*(variables[u] for u in sorted(neighbors))))
        if len(neighbors) == 1:
            continue
        if len(neighbors) == 2:
            clauses += [(-a,-b) for a,b in columns]
            continue
        clauses.append(tuple(x for v in sorted(neighbors) for x in variables[v][1:]))
        for i in range(1,colors):
            suffix = ()
            if i + 1 != colors:
                last += 1
                suffix = (last,)
                clauses.append((-last,) + tuple(x for v in sorted(neighbors) for x in variables[v][i+1:]))
            clauses += [(-a,-b) + suffix for a,b in combinations(columns[i],2)]
    return last, clauses


def verify_rup(variables, clauses, proof):
    db = dict(enumerate(map(frozenset,clauses),1))
    high = len(db)
    additions = 0
    contradiction = False
    for line_no, line in enumerate(proof,1):
        parts = line.split()
        if not parts:
            continue
        idx = int(parts[0])
        require(parts[-1] == "0" and idx >= high, f"LRAT ID/terminator at {line_no}")
        if parts[1] == "d":
            for old in map(int, parts[2:-1]):
                db.pop(old,None)
            continue
        require(idx > high, "clause ID collision")
        high = idx
        items = [int(x) for x in parts[1:-1]]
        end = items.index(0)
        lemma = frozenset(items[:end])
        require(all(0 < abs(x) <= variables and -x not in lemma for x in lemma), "invalid LRAT literal")
        assumed = {-x for x in lemma}
        hints = items[end+1:]
        require(hints and all(x in db for x in hints), "invalid LRAT hint")
        for pos, hint in enumerate(hints,1):
            premise = db[hint]
            require(not premise.intersection(assumed), "satisfied LRAT hint")
            unknown = premise - {-x for x in assumed}
            if not unknown:
                require(pos == len(hints), "trailing hints after conflict")
                break
            require(len(unknown) == 1, "non-unit LRAT hint")
            assumed.update(unknown)
        else:
            raise ValueError("LRAT step did not contradict")
        db[idx] = lemma
        additions += 1
        contradiction |= not lemma
    require(contradiction, "no empty clause")
    return additions


def lower_bound(rotation, k, proof):
    require(type(k) is int and 1 <= k <= 15, "palette bound")
    edges, faces = spherical_rotation(rotation)
    size, clauses = cnf(rotation,k)
    additions = verify_rup(size,clauses,proof)
    return k+1, edges, faces, size, len(clauses), additions


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", action="store_true")
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    try:
        require(args.certificate.stat().st_size <= 2_000_000, "certificate exceeds 2 MB")
        doc = json.loads(args.certificate.read_text())
        value, *_ = lower_bound(doc["rotation"], doc["k"], doc["lrat"].splitlines())
        record = json.loads((Path(__file__).parent / "best" / "record.json").read_text())
        threshold = int(record["objective"]["threshold"])
        if args.baseline and record["active"] is not None:
            require(value == threshold, "baseline disagrees with record")
    except (OSError, ValueError, KeyError, TypeError, IndexError, AttributeError) as error:
        print(f"Invalid certificate: {error}")
        return 2
    if not args.baseline and value <= threshold:
        print("No improvement")
        return 1
    print(json.dumps({"value": str(value)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
