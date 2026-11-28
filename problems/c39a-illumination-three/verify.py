"""Check a Hadwiger illumination number in three dimensions certificate using exact arithmetic."""
import argparse
from fractions import Fraction
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MAX_BYTES = 2_000_000


def require(condition, message):
    if not condition:
        raise ValueError(message)


def fields(obj, *names):
    require(type(obj) is dict and set(obj) == set(names), "unexpected certificate fields")


def integer(value, lower, upper):
    require(type(value) is int and lower <= value <= upper, "integer out of range")
    return value


def rational(value):
    if type(value) is int:
        return Fraction(integer(value, -(10**80), 10**80))
    require(type(value) is str and 0 < len(value) <= 162, "expected a short integer or fraction")
    parts = value.split("/")
    require(len(parts) <= 2 and all(p.isascii() and p.removeprefix("-").isdigit() for p in parts),
            "expected an integer or fraction")
    return Fraction(value)


def no_duplicates(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "duplicate JSON key")
        result[key] = value
    return result


def read(path):
    require(path.is_file() and path.stat().st_size <= MAX_BYTES, "expected a file of at most 2 MB")
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=no_duplicates)


def compare(a, b):
    return (a > b) - (a < b)


def display(value):
    return f"{SYMBOL} {INEQUALITY} {value}"

SYMBOL = 'C39a'
INEQUALITY = '≥'
DIRECTION = 1

def score(doc):
    fields(doc,"planes","vertices","obstructions","colors")
    vertices = doc["vertices"]
    require(type(vertices) is list and 2 <= len(vertices) <= 25, "vertex count out of range")
    require(all(type(v) is list and len(v) == 3 for v in vertices), "expected 3D vertices")
    vertices = [tuple(map(rational,v)) for v in vertices]
    require(len(set(vertices)) == len(vertices), "duplicate point")
    planes = doc["planes"]
    require(type(planes) is list and 4 <= len(planes) <= 60, "plane count out of range")
    require(all(type(h) is list and len(h) == 4 for h in planes), "expected normal and offset")
    planes = [tuple(map(rational,h)) for h in planes]
    # Supply a bounded convex body by intersecting with a large box.
    # Its facets have no effect at the listed boundary points.
    require(all(any(h[:3]) and h[3] > 0 for h in planes), "planes must contain zero strictly")
    active = []
    for point in vertices:
        slacks = [h[3] - sum(a*x for a,x in zip(h,point)) for h in planes]
        require(min(slacks) == 0, "claimed boundary point is not on the boundary")
        active.append({j for j,s in enumerate(slacks) if s == 0})
    forbidden = set()
    data = doc["obstructions"]
    require(type(data) is list and 1 <= len(data) <= 6000, "obstruction count out of range")
    for item in data:
        fields(item,"vertices","terms")
        ids,terms = item["vertices"],item["terms"]
        require(type(ids) is list and 2 <= len(ids) <= 4, "an obstruction needs 2 to 4 points")
        ids = {integer(i,0,len(vertices)-1) for i in ids}
        require(len(ids) >= 2, "repeated obstruction point")
        normals = set().union(*(active[i] for i in ids))
        require(type(terms) is list and 2 <= len(terms) <= 4, "an obstruction needs 2 to 4 terms")
        result = [0,0,0]
        for pair in terms:
            require(type(pair) is list and len(pair) == 2, "expected plane index and weight")
            index = integer(pair[0],0,len(planes)-1)
            weight = rational(pair[1])
            require(index in normals and weight > 0, "inactive plane or nonpositive weight")
            result = [v + weight*h for v,h in zip(result,planes[index])]
        require(not any(result), "weighted normals do not sum to zero")
        forbidden.add(sum(1 << i for i in ids))

    k = integer(doc["colors"],2,min(15,len(vertices)))
    blocked = [[] for _ in vertices]
    for edge in forbidden:
        for i in range(len(vertices)):
            if edge >> i & 1:
                blocked[i].append(edge)
    order = sorted(range(len(vertices)),key=lambda i: -len(blocked[i]))
    groups = [0]*(k-1)
    visits = 0

    def colorable(depth, used):
        nonlocal visits
        if depth == len(order):
            return True
        visits += 1
        require(visits <= 200_000, "coloring search exceeds the checker budget")
        i = order[depth]
        for j in range(min(used+1,len(groups))):
            new = groups[j] | (1 << i)
            if any(new & e == e for e in blocked[i]):
                continue
            groups[j] = new
            if colorable(depth+1,max(used,j+1)):
                return True
            groups[j] ^= 1 << i
        return False

    require(not colorable(0,0), "boundary points can be partitioned into fewer groups")
    return k


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--baseline", action="store_true")
    args = parser.parse_args()
    try:
        candidate = score(read(args.file))
        if not args.baseline:
            record = read(ROOT / "best" / "record.json")
            incumbent = score(read(ROOT / "best" / record["active"]))
            if DIRECTION * compare(candidate, incumbent) <= 0:
                print("No improvement: the certified bound did not improve")
                return 1
        print(json.dumps({"value": display(candidate)}, ensure_ascii=False))
        return 0
    except (ValueError, OSError, ArithmeticError, RecursionError) as exc:
        print(f"Invalid certificate: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
