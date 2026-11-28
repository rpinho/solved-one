"""Check a KLS inverse Cheeger constant certificate using exact arithmetic."""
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

SYMBOL = 'C20c'
INEQUALITY = '≥'
DIRECTION = 1

from itertools import combinations, product
from math import factorial, prod


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def det(rows):
    rows = [list(row) for row in rows]
    value = 1
    for i in range(len(rows)):
        pivot = next((j for j in range(i, len(rows)) if rows[j][i]), None)
        if pivot is None:
            return 0
        if pivot != i:
            rows[i], rows[pivot] = rows[pivot], rows[i]
            value = -value
        p = rows[i][i]
        value *= p
        for j in range(i + 1, len(rows)):
            if rows[j][i]:
                ratio = Fraction(rows[j][i], p)
                for k in range(i + 1, len(rows)):
                    rows[j][k] -= ratio * rows[i][k]
    return value


def minus(a, b):
    return tuple(x-y for x, y in zip(a, b))


def vertices(data, min_dim=1, max_dim=4, max_points=24):
    require(type(data) is list and 2 <= len(data) <= max_points, "vertex count out of range")
    require(type(data[0]) is list and min_dim <= len(data[0]) <= max_dim, "dimension out of range")
    d = len(data[0])
    require(all(type(p) is list and len(p) == d for p in data), "inconsistent dimension")
    points = [tuple(map(rational, p)) for p in data]
    require(len(set(points)) == len(points), "duplicate vertex")
    return points, d


def simplex_determinant(points):
    return det([minus(p, points[0]) for p in points[1:]])


def affine_axes(points, d):
    ambient = len(points[0])
    if ambient == d:
        return tuple(range(d))
    edges = [minus(p, points[0]) for p in points[1:]]
    # Row elimination reveals independent coordinate columns.
    basis = []
    for row in edges:
        row = list(row)
        for column, vector in basis:
            weight = row[column]
            row = [a-weight*b for a, b in zip(row, vector)]
        for column, value in enumerate(row):
            if value:
                basis.append((column, [a/value for a in row]))
                break
        if len(basis) == d:
            return tuple(column for column, _ in basis)
    raise ValueError("polytope has deficient affine dimension")


def supporting_planes(points, d):
    """Enumerate each facet once, with a normal pointing outward."""
    axes = affine_axes(points, d)
    local = [tuple(p[j] for j in axes) for p in points]
    seen = set()
    for indices in combinations(range(len(local)), d):
        origin = local[indices[0]]
        edges = [minus(local[i], origin) for i in indices[1:]]
        normal = tuple((-1)**j * det([row[:j]+row[j+1:] for row in edges]) for j in range(d))
        if not any(normal):
            continue
        c = dot(normal, origin)
        signs = [dot(normal, point)-c for point in local]
        if min(signs) == max(signs) == 0:
            raise ValueError("polytope has deficient affine dimension")
        if min(signs) < 0 < max(signs):
            continue
        face = tuple(i for i, s in enumerate(signs) if s == 0)
        if face in seen:
            continue
        seen.add(face)
        if max(signs) > 0:
            normal, c = tuple(-v for v in normal), -c
        yield face, normal, c


def simplices(points, d):
    if d == 1:
        axis, = affine_axes(points, 1)
        endpoints = sorted(points, key=lambda p: p[axis])
        require(endpoints[0] != endpoints[-1], "polytope has deficient affine dimension")
        yield endpoints[0], endpoints[-1]
        return
    if len(points) == d+1:
        yield tuple(points)
        return
    # Cone a triangulation of each nonincident facet to the first point.
    for face, _, _ in supporting_planes(points, d):
        if 0 not in face:
            for boundary in simplices([points[i] for i in face], d-1):
                yield (points[0], *boundary)


def weighted_simplices(points, d):
    pieces = [(simplex, abs(simplex_determinant(simplex))) for simplex in simplices(points, d)]
    volume_units = sum(weight for _, weight in pieces)
    require(volume_units > 0, "polytope has deficient affine dimension")
    return pieces, volume_units


def covariance(pieces, mass, d):
    mean = [0]*d
    moment = [[0]*d for _ in range(d)]
    for simplex, weight in pieces:
        sums = [sum(p[i] for p in simplex) for i in range(d)]
        for i in range(d):
            mean[i] += weight * sums[i]
            for j in range(d):
                moment[i][j] += weight * (sums[i]*sums[j] + sum(p[i]*p[j] for p in simplex))
    mean = [Fraction(m, mass*(d+1)) for m in mean]
    return [[Fraction(moment[i][j], mass*(d+1)*(d+2)) - mean[i]*mean[j]
             for j in range(d)] for i in range(d)]
from math import comb


def slice_probability(knots, degree, threshold):
    """Integrate a halfspace over a uniform simplex by confluent divided differences."""
    knots = sorted(knots)
    d = len(knots)-1
    values = [(threshold-a)**degree if a <= threshold else 0 for a in knots]
    for order in range(1, d+1):
        column = []
        for i in range(d+1-order):
            a, b = knots[i], knots[i+order]
            if a != b:
                column.append(Fraction(values[i+1]-values[i], b-a))
            elif a <= threshold and order <= degree:
                column.append((-1)**order * comb(degree, order) * (threshold-a)**(degree-order))
            else:
                column.append(0)
        values = column
    return (-1)**d * values[0]


def score(doc):
    fields(doc, "vertices", "normal", "offset")
    points, d = vertices(doc["vertices"])
    a = doc["normal"]
    require(type(a) is list and len(a) == d, "normal dimension mismatch")
    normal = tuple(map(rational, a))
    require(any(normal), "normal must be nonzero")
    offset = rational(doc["offset"])
    pieces, mass = weighted_simplices(points, d)
    total = density = 0
    for simplex, weight in pieces:
        knots = [dot(normal, point) for point in simplex]
        total += weight * slice_probability(knots, d, offset)
        # d=1 uses a right-continuous derivative. A nonzero-volume simplex
        # cannot have all knots equal for a nonzero normal.
        density += weight * d * slice_probability(knots, d-1, offset)
    require(0 < total < mass and density > 0, "cut must split positive volume")
    cov = covariance(pieces, mass, d)
    variance = dot(normal, [dot(row, normal) for row in cov])
    return Fraction(min(total, mass-total)**2, density**2 * variance)


def display(value):
    return f"{SYMBOL} ≥ sqrt({value})"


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
