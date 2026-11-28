# Adapted from the linked MIT-licensed math-certificates packet.
# MIT License
#
# Copyright (c) 2026 Ricardo Pinho
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

INDEPENDENT = 7
TRANSITIVE = 3
"""Exact independent-set and transitive-tournament exclusion."""
from functools import cache


def require(ok, message):
    if not ok:
        raise ValueError(message)


def evaluate(data):
    n, edges = data["vertices"], data["arcs"]
    require(type(n) is int and 1 <= n <= 150 and type(edges) is list, "invalid graph order")
    adj = [0]*n
    adjacent = [0]*n
    for pair in edges:
        require(type(pair) is list and len(pair) == 2 and
                all(type(v) is int and 0 <= v < n for v in pair), "invalid arc")
        a, b = pair
        require(a != b and not adjacent[a] >> b & 1, "loop, duplicate or opposite arc")
        adj[a] |= 1 << b
        adjacent[a] |= 1 << b
        adjacent[b] |= 1 << a
    full = (1 << n) - 1
    nonneighbor = [full ^ (row | (1 << v)) for v, row in enumerate(adjacent)]

    def has_pattern(target, masks, ordered):
        @cache
        def exists(candidates, goal):
            if goal == 1:
                return bool(candidates)
            while candidates.bit_count() >= goal:
                bit = candidates & -candidates
                v = bit.bit_length() - 1
                next_candidates = candidates & masks[v]
                if not ordered:
                    next_candidates &= -2*bit
                if exists(next_candidates, goal-1):
                    return True
                candidates ^= bit
            return False

        # When choosing the source of a transitive tournament, all of its
        # present outneighbors remain eligible regardless of numerical label.
        if ordered:
            return any(exists_full(mask, target-1, masks) for mask in masks)
        return exists(full, target)

    def exists_full(mask, size, outgoing):
        if size == 1:
            return bool(mask)
        if mask.bit_count() < size:
            return False
        candidates = mask
        while candidates:
            bit = candidates & -candidates
            candidates ^= bit
            if exists_full(mask & outgoing[bit.bit_length()-1], size-1, outgoing):
                return True
        return False

    require(not has_pattern(INDEPENDENT, nonneighbor, False), "independent set is present")
    require(not has_pattern(TRANSITIVE, adj, True), "transitive tournament is present")
    return n + 1


def better(score, current):
    return score > current


import argparse
import json
from pathlib import Path
import sys
from fractions import Fraction

def run():
    parser = argparse.ArgumentParser()
    parser.add_argument("--baseline", action="store_true")
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    try:
        record = json.loads((root / "best" / "record.json").read_text())
        current = Fraction(record["value"])
        with args.file.open() as stream:
            proposal = json.load(stream, parse_float=lambda _: None)
        score = evaluate(proposal)
        if not isinstance(score, (int, Fraction)) or type(score) is bool:
            raise ValueError("expected an exact score")
        if args.baseline:
            if score != current:
                raise ValueError("baseline score disagrees with the record")
        elif not better(score, current):
            print("No improvement: not strictly better")
            return 1
    except (ArithmeticError, AssertionError, IndexError, KeyError, OSError,
            RecursionError, TypeError, ValueError) as error:
        print(f"Invalid certificate: {error}")
        return 2
    print(json.dumps({"value": str(score)}))
    return 0

if __name__ == "__main__":
    sys.exit(run())
