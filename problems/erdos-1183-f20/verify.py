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

DIMENSION = 20
LOWER = 11
SEED_UPPER = 12
"""Replay both weighted-poset exclusion trees from the Erdős #1183 packet."""
import base64
import gzip
import io
from itertools import combinations
import json
import zlib


def require(condition, message):
    if not condition:
        raise ValueError(message)


def replay(encoded, word, colour, threshold):
    # Bound expansion even for a hostile submission.
    compressed = base64.b64decode(encoded, validate=True)
    decoder = zlib.decompressobj(wbits=31)
    raw = decoder.decompress(compressed, 32_000_000)
    require(decoder.eof and not decoder.unused_data, "incomplete or oversized tree")
    stream = io.BytesIO(raw)
    header = json.loads(stream.readline())
    n = len(word) - 1
    require((header["n"], header["word"], header["colour"], header["threshold"])
            == (n, word, colour, threshold), "tree binding")
    allowed = {i for i, bit in enumerate(word) if bit == str(colour)}
    visited = 0

    def visit(base, downsets, remaining):
        nonlocal visited
        visited += 1
        require(len(downsets) < threshold, "threshold reached")
        edges = json.loads(stream.readline())
        require(type(edges) is list and len(edges) == len(downsets) * remaining,
                "incomplete branch list")
        children = []
        for edge, (ideal, weight) in zip(
                edges, ((mask, w) for mask in downsets for w in range(1, remaining + 1))):
            require(type(edge) is list and len(edge) == 3 and
                    all(type(x) is int for x in edge) and edge[:2] == [ideal, weight],
                    "branch label")
            bad = edge[2]
            if bad != -1:
                require(bad in downsets and bad & ideal == ideal
                        and base + downsets[bad] + weight not in allowed, "unsound prune")
            else:
                new = {mask: s + weight for mask, s in downsets.items() if mask & ideal == ideal}
                require(all(base + s in allowed for s in new.values()), "invalid child")
                children.append((new, weight))
        high_bit = 1 << max(downsets).bit_length()
        for new, weight in children:
            extended = downsets | {mask | high_bit: size for mask, size in new.items()}
            visit(base, extended, remaining - weight)

    for base in sorted(allowed):
        require(json.loads(stream.readline()) == {"root": base}, "missing root")
        visit(base, {0: 0}, n - base)
    require(not stream.read().strip() and header["nodes"] == visited, "tree count or trailing data")


def evaluate(data):
    n = DIMENSION
    low = LOWER
    word, upper, trees = data["word"], data["upper"], data["trees"]
    require(type(word) is str and len(word) == n + 1 and set(word) == {"0", "1"},
            "rank word")
    require(type(upper) is int and low <= upper <= n + 1, "upper bound out of range")
    require(type(trees) is list and len(trees) == 2, "expected both trees")
    for colour, tree in enumerate(trees):
        replay(tree, word, colour, upper + 1)
    return upper


def prove_lower(data):
    """Check a resolution refutation of a finite sublattice hypergraph."""
    families, steps = data["families"], data["resolutions"]
    n = DIMENSION
    require(type(families) is list and 1 <= len(families) <= 18_000
            and type(steps) is list and 1 <= len(steps) <= 60_000,
            "hypergraph proof size")
    clauses = []
    for row in families:
        require(type(row) is list and SEED_UPPER <= len(row) <= 2*SEED_UPPER-1
                and all(type(x) is int and 0 <= x < 2**n for x in row),
                "wrong family dimension or size")
        family = set(row)
        require(len(family) == len(row) and all((a|b) in family and (a&b) in family
                 for a,b in combinations(row,2)), "family lacks union/intersection closure")
        clause = frozenset(x+1 for x in family)
        clauses.extend((clause, frozenset(-x for x in clause)))
    for step in steps:
        require(type(step) is list and len(step) == 3 and all(type(x) is int for x in step),
                "invalid resolution step")
        a,b,pivot = step
        require(0 <= a < len(clauses) and 0 <= b < len(clauses)
                and 1 <= pivot <= (1 << n), "resolution reference")
        left,right = clauses[a],clauses[b]
        require(pivot in left and -pivot in right, "resolution pivots have wrong signs")
        resolvent = (left - {pivot}) | (right - {-pivot})
        require(len(resolvent) <= 512, "resolution clause too long")
        clauses.append(resolvent)
    require(not clauses[-1], "resolution proof does not derive an empty clause")
    return SEED_UPPER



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
        current = record["value"]
        with args.file.open() as stream:
            proposal = json.load(stream, parse_float=lambda _: None)
        require(type(proposal) is dict, "expected a proof object")
        kind = proposal.get("kind", "rank")
        require(kind in ("rank", "lower"), "unknown proof kind")
        if kind == "lower":
            settled = prove_lower(proposal)
            value = f"f({DIMENSION}) = {settled}"
        else:
            result = evaluate(proposal)
            settled = result == LOWER
            value = f"f({DIMENSION}) = {result}" if settled else str(result)
        if args.baseline:
            if value != current:
                raise ValueError("baseline score disagrees with the record")
        elif not settled or not current.isdigit():
            print("No improvement: not strictly better")
            return 1
    except (ArithmeticError, AssertionError, IndexError, KeyError, OSError,
            RecursionError, TypeError, ValueError) as error:
        print(f"Invalid certificate: {error}")
        return 2
    print(json.dumps({"value": value, "settled": bool(settled)}))
    return 0

if __name__ == "__main__":
    sys.exit(run())
