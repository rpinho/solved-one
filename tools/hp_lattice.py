"""Verify a hydrophobic-polar lattice conformation using integer coordinates."""

import argparse
from itertools import combinations, pairwise
import json
from pathlib import Path

from objectives import compare_bound

MAX_BYTES = 2_000_000


def lattice_distance(left, right):
    return sum(abs(a - b) for a, b in zip(left, right))


def energy(points, sequence, dimension):
    if type(points) is not list or len(points) != len(sequence):
        raise ValueError(f"expected {len(sequence)} lattice points")
    for point in points:
        if type(point) is not list or len(point) != dimension:
            raise ValueError(f"expected {dimension} coordinates per point")
        if any(type(coordinate) is not int for coordinate in point):
            raise ValueError("coordinates must be integers")

    points = list(map(tuple, points))
    if len(set(points)) != len(points):
        raise ValueError("repeated lattice site")
    if any(lattice_distance(left, right) != 1 for left, right in pairwise(points)):
        raise ValueError("consecutive points must be unit lattice neighbours")

    hydrophobic = [index for index, bead in enumerate(sequence) if bead == "H"]
    return -sum(
        j > i + 1 and lattice_distance(points[i], points[j]) == 1
        for i, j in combinations(hydrophobic, 2)
    )


def read_certificate(path):
    with path.open("rb") as source:
        data = source.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("expected a JSON file of at most 2 MB")
    return json.loads(data.decode("utf-8"))


def main(problem):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", action="store_true")
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        record = json.loads((problem / "best" / "record.json").read_text(encoding="utf-8"))
        sequence = (problem / "sequence.txt").read_text(encoding="ascii").strip()
        if len(sequence) != record["params"]["N"] or set(sequence) - {"H", "P"}:
            raise ValueError("invalid benchmark sequence")
        value = str(energy(read_certificate(args.file), sequence, record["params"]["D"]))
        comparison = compare_bound(record, value)
        if args.baseline:
            if record.get("certificate") != "withheld" and comparison != 0:
                raise ValueError(f"baseline energy {value} does not match record {record['value']}")
        elif comparison <= 0:
            print("No improvement: energy is not strictly lower")
            return 1
    except (OSError, ValueError, KeyError, RecursionError) as exc:
        print(f"Invalid certificate: {exc}")
        return 2

    print(json.dumps({"value": value}))
    return 0
