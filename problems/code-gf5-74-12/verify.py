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

K = 12
N = 74
"""Exact distance by complete projective-message enumeration in integer bit planes."""
from itertools import repeat


def require(ok, message):
    if not ok:
        raise ValueError(message)


def matrix_rank(matrix):
    g = [row[:] for row in matrix]
    rank = 0
    for j in range(len(g[0])):
        for i in range(rank, len(g)):
            if g[i][j]:
                break
        else:
            continue
        g[rank], g[i] = g[i], g[rank]
        row = g[rank]
        inverse = pow(row[j], -1, 5)
        for i in range(rank+1,len(g)):
            mult = g[i][j]*inverse % 5
            if mult:
                g[i] = [(a-mult*b)%5 for a,b in zip(g[i],row)]
        rank += 1
        if rank == len(g):
            break
    return rank


def field_masks(coeffs):
    # Bit i records the exact column evaluation for the message with
    # base-five digits i. Each newly added digit appends five blocks.
    rows = (1, 0, 0, 0, 0)
    bits = 1
    for c in coeffs:
        previous = rows
        rows = tuple(previous[r] | (previous[(r-c)%5] << bits)
                     | (previous[(r-2*c)%5] << (2*bits))
                     | (previous[(r-3*c)%5] << (3*bits))
                     | (previous[(r-4*c)%5] << (4*bits)) for r in range(5))
        bits *= 5
    return rows, bits


def zero_mask(coeffs, target):
    if not coeffs:
        return int(target == 0)
    rows, bits = field_masks(coeffs[:-1])
    c = coeffs[-1]
    return (rows[target] | (rows[(target-c)%5] << bits)
            | (rows[(target-2*c)%5] << (2*bits))
            | (rows[(target-3*c)%5] << (3*bits))
            | (rows[(target-4*c)%5] << (4*bits)))


def max_planes(planes, positions):
    answer = 0
    for plane in reversed(planes):
        answer <<= 1
        matches = plane & positions
        if matches:
            answer |= 1
            positions = matches
    return answer


def maximum_zeros(columns, k, n):
    record = 0
    for first in range(k):
        planes = [0] * n.bit_length()
        for column in columns:
            carry = zero_mask(column[first+1:], (-column[first])%5)
            level = 0
            while carry:
                plane = planes[level]
                planes[level] = plane ^ carry
                carry &= plane
                level += 1
        record = max(record, max_planes(planes, (1 << 5**(k-first-1))-1))
    return record


def evaluate(data):
    g, distance, message = data["generator"], data["distance"], data["minimum_message"]
    require(type(g) is list and len(g) == K and
            all(type(row) is list and len(row) == N and
                all(type(x) is int and 0 <= x < 5 for x in row) for row in g),
            "invalid generator dimensions or field entry")
    require(matrix_rank(g) == K, "generator is rank deficient")
    require(type(distance) is int and 1 <= distance <= N and
            type(message) is list and len(message) == K and
            all(type(v) is int and 0 <= v < 5 for v in message) and any(message),
            "invalid distance or minimum-weight message")
    columns = list(zip(*g))
    weight = sum(sum(a*b for a,b in zip(message,col))%5 != 0 for col in columns)
    require(weight == distance, "minimum-weight witness does not attain claimed distance")
    require(N - maximum_zeros(columns, K, N) == distance,
            "exhaustive codeword weight disagrees with claim")
    return distance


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
