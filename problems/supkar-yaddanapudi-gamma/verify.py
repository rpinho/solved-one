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

"""Exact chromatic derivative by sums of falling factorials."""
from functools import cache
from itertools import combinations
from math import factorial


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def evaluate(data):
    n, edges, claim = data["n"], data["edges"], data["gamma"]
    require(type(n) is int and 4 <= n <= 16 and type(edges) is list and type(claim) is int,
            "graph order or claim")
    graph = [0]*n
    for edge in edges:
        require(type(edge) is list and len(edge) == 2 and
                all(type(x) is int and 0 <= x < n for x in edge), "edge")
        a, b = edge
        require(a != b and not graph[a] >> b & 1, "loop or repeated edge")
        graph[a] |= 1 << b
        graph[b] |= 1 << a
    all_vertices = (1 << n) - 1
    for a, b in combinations(range(n),2):
        left = all_vertices ^ (1 << a | 1 << b)
        todo = left & -left
        while todo:
            bit = todo & -todo
            todo ^= bit
            left ^= bit
            todo |= graph[bit.bit_length()-1] & left
        require(not left, "not 3-connected")
    parts = [1, 0]
    odd = False
    while True:
        new = [0, 0]
        for side in (0, 1):
            bits = parts[side]
            while bits:
                bit = bits & -bits
                bits ^= bit
                new[1-side] |= graph[bit.bit_length()-1]
        if (parts[0] | new[0]) & (parts[1] | new[1]):
            odd = True
            break
        new = [a | b for a, b in zip(new, parts)]
        if new == parts:
            break
        parts = new
    require(odd, "bipartite graph")
    independent = [True]*(1 << n)
    for mask in range(1,1 << n):
        low = mask & -mask
        rest = mask ^ low
        independent[mask] = independent[rest] and not (graph[low.bit_length()-1] & rest)

    @cache
    def partitions(mask):
        if not mask:
            return (1,)
        first = mask & -mask
        rest = mask ^ first
        candidates = rest & ~graph[first.bit_length()-1]
        classes = [0]*(mask.bit_count()+1)
        subset = candidates
        while True:
            if independent[subset]:
                for k,count in enumerate(partitions(rest ^ subset), 1):
                    classes[k] += count
            if not subset:
                break
            subset = (subset-1) & candidates
        return tuple(classes)

    # For k >= 3, the falling factorial (q)_k has a simple root at 2.
    if n > 12:
        # A 12-vertex witness cannot beat the frozen 11-vertex record.
        raise ValueError("order exceeds the certificate search range")
    counts = partitions(all_vertices)
    chi_prime = sum(counts[k]*2*(-1)**(k-3)*factorial(k-3) for k in range(3,n+1))
    require((-1)**(n-1)*chi_prime == 2*claim and claim < 0, "derivative or sign claim fails")
    return 1000*n + len(edges)


def better(score, current):
    return score < current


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
