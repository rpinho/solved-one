"""Certify an OEIS incumbent or a strictly better finite construction."""

import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations
import json
from math import gcd, lcm
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent


def unique_keys(pairs):
    data = {}
    for key, value in pairs:
        if key in data:
            raise ValueError("duplicate JSON key")
        data[key] = value
    return data


def read(path):
    with path.open("rb") as source:
        data = source.read(2_000_001)
    if len(data) > 2_000_000:
        raise ValueError("certificate exceeds 2 MB")
    return json.loads(data.decode("utf-8"), object_pairs_hook=unique_keys)


def need(ok, message):
    if not ok:
        raise ValueError(message)


def field(data, key):
    need(type(data) is dict and data.keys() == {key}, f"expected only '{key}'")
    items = data[key]
    need(type(items) is list and bool(items), f"'{key}' must be a nonempty array")
    return items


def integers(item, length):
    need(type(item) is list and len(item) == length
         and all(type(x) is int for x in item), f"expected {length} integers")
    return tuple(item)


def points(data, length=2, board=None):
    items = [integers(item, length) for item in field(data, "points")]
    need(len(set(items)) == len(items), "repeated point")
    if board is not None:
        need(all(0 <= x < board for item in items for x in item), "point outside board")
    return items


N = 28
MAXIMIZE = False


NEIGHBORS = ((0, 1), (1, 0), (0, -1), (-1, 0))


def score(data):
    colours = {}
    for item in field(data, "cells"):
        row, col, colour = integers(item, 3)
        need((row, col) not in colours, "repeated tile")
        need(0 <= colour < N, "colour outside palette")
        colours[row, col] = colour
    root = next(iter(colours))
    frontier = [root]
    visited = {root}
    contacts = set()
    while frontier:
        row, col = frontier.pop()
        source = colours[row, col]
        for dr, dc in NEIGHBORS:
            neighbor = (row + dr, col + dc)
            if neighbor in colours:
                target = colours[neighbor]
                if source != target:
                    contacts.add(tuple(sorted((source, target))))
                if neighbor not in visited:
                    visited.add(neighbor)
                    frontier.append(neighbor)
    need(len(visited) == len(colours), "disconnected polyomino")
    need(len(contacts) == N * (N - 1) // 2, "missing colour contact")
    return len(colours)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--baseline", action="store_true")
    args = parser.parse_args()
    try:
        candidate = score(read(args.file))
        record = read(ROOT / "best" / "record.json")
        if args.baseline:
            need(str(candidate) == record["value"], "incumbent score differs from record")
        else:
            incumbent = score(read(ROOT / "best" / record["active"]))
            better = candidate > incumbent if MAXIMIZE else candidate < incumbent
            if not better:
                print("No improvement: score is not strictly better")
                return 1
        print(json.dumps({"value": str(candidate)}))
        return 0
    except (ValueError, OSError, ArithmeticError, RecursionError) as exc:
        print(f"Invalid certificate: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
