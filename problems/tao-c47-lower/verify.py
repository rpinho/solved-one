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

"""Integer version of the round-nine periodic rectangles verifier."""
from bisect import bisect_left, bisect_right
from fractions import Fraction
import json
import base64
import zlib


def integer_rows(rows, width):
    if type(rows) is not list or any(type(row) is not list or len(row) != width
            or any(type(x) is not int or x.bit_length() > 160 for x in row) for row in rows):
        raise ValueError("invalid coordinate or mass row")
    return rows


def union_area(rectangles):
    events = []
    for index, (x0, x1, y0, y1) in enumerate(rectangles):
        events.extend(((x0, 1, index), (x1, -1, index)))
    active = set()
    last = 0
    area = 0
    for x, direction, index in sorted(events):
        if last != x and active:
            covered = 0
            end = 0
            for y0, y1 in sorted((rectangles[i][2], rectangles[i][3]) for i in active):
                if y1 > end:
                    covered += y1 - max(y0, end)
                    end = y1
            area += (x - last) * covered
        if direction == 1:
            active.add(index)
        else:
            active.remove(index)
        last = x
    return area


def evaluate(data):
    decoder = zlib.decompressobj()
    raw = decoder.decompress(base64.b64decode(data["geometry"], validate=True), 5_000_000)
    if not decoder.eof or decoder.unused_data:
        raise ValueError("incomplete or oversized geometry")
    geometry = json.loads(raw)
    px, py, scale, mass_scale = geometry["scales"]
    if not all(type(x) is int and 0 < x < 2**160 for x in (px, py, scale, mass_scale)):
        raise ValueError("positive integer scales required")
    lam = Fraction(geometry["level"])
    claim = certificate_rational(data["claim"])
    if not 0 < lam < 2**128 or claim <= 0:
        raise ValueError("invalid level or claim")
    points = integer_rows(geometry["points"], 3)
    if not 1 <= len(points) <= 3000 or not all(0 <= x < px and 0 <= y < py and w > 0
                 for x, y, w in points) or len({(x, y) for x, y, w in points}) != len(points):
        raise ValueError("invalid atom domain or duplicate atom")
    points.sort()
    xs = [x for x, _, _ in points]
    total = sum(w for _, _, w in points)
    rows = integer_rows(geometry["witnesses"], 9)
    if not 1 <= len(rows) <= 10_000:
        raise ValueError("witness count")
    rectangles = []
    max_radius = 0
    for a, b, c, d, radius, x0, x1, y0, y1 in rows:
        if not (a <= b and c <= d and 0 < radius <= 2 * min(px, py)
                and 0 <= x0 < x1 <= px and 0 <= y0 < y1 <= py
                and x0 >= b - radius and x1 <= a + radius
                and y0 >= d - radius and y1 <= c + radius):
            raise ValueError("rectangle outside its witness square")
        mass = 0
        for tile in range(a // px, b // px + 1):
            lo = bisect_left(xs, a - tile * px)
            hi = bisect_right(xs, b - tile * px)
            mass += sum(w * ((d - y) // py - (c - y - 1) // py)
                        for _, y, w in points[lo:hi])
        if mass * scale**2 * lam.denominator <= 4 * lam.numerator * radius**2 * mass_scale:
            raise ValueError("insufficient mass for witness")
        rectangles.append((x0, x1, y0, y1))
        max_radius = max(radius, max_radius)
    q = Fraction(union_area(rectangles) * mass_scale, total * scale**2) * lam
    k = 1 + max_radius // min(px, py)
    n = data["tiles"]
    if type(n) is not int or not 2*k < n <= 10**30 or q * Fraction((n-2*k)**2, n*n) <= claim:
        raise ValueError("finite tiled lower bound does not clear the claim")
    return q


def better(score, current):
    return score > current


import argparse
import json
from pathlib import Path
import sys
from fractions import Fraction

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from objectives import certificate_rational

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
            if record.get("certificate") != "withheld" and score != current:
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
