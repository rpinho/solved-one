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

"""Count exact K5 graphon densities with the bipartite four-cycle lift."""
from fractions import Fraction


def require(condition, message):
    if not condition:
        raise ValueError(message)


def bit_members(mask):
    while mask:
        low = mask & -mask
        yield low.bit_length() - 1
        mask ^= low


def table_mask(classes, support):
    return [sum(1 << (x ^ z) for z in support) for x in range(classes)]


def layers(vertices, one, fractional, classes):
    levels = [(1 << classes) - 1]
    for x in vertices:
        following = [0] * (len(levels) + 1)
        for i, mask in enumerate(levels):
            following[i] |= mask & one[x]
            following[i + 1] |= mask & fractional[x]
        levels = following
    return levels


def base_density(weights, den, part, one, fr, classes):
    m = 0
    w3 = [den**(3-i) * part**i for i in range(4)]
    for a in bit_members(one[0] | fr[0]):
        for b in bit_members((one[0] | fr[0]) & (one[a] | fr[a])):
            pref = weights[a] * weights[b] * weights[a ^ b]
            masks = layers((0, a, b), one, fr, classes)
            val = 0
            for i, mask in enumerate(masks):
                row = 0
                for c in bit_members(mask):
                    row += sum(w * (den*(other & one[c]).bit_count()
                                + part*(other & fr[c]).bit_count())
                               for w, other in zip(w3, masks) if other)
                val += w3[i] * row
            m += pref * val
    return classes * m


def lift_term(one, fr, allowed, den, part, mask, pairs, classes):
    # The bilinear sign orients each edge from side 0 to side 1.
    # Translating within side 0 adds each linear vertex term twice to
    # a four-cycle exponent. Thus one root per side suffices.
    def parity(x):
        return x.bit_count() & 1

    def negative(a, b):
        if parity(a & mask):
            a, b = b, a
        return sum(parity(a & i) * parity(b & j) for i, j in pairs) & 1

    weights4 = [den**(4-i) * part**i for i in range(5)]
    tot = 0
    for a in (0, mask & -mask):
        for b in bit_members(fr[a]):
            for d in bit_members(fr[a] & one[b]):
                for c in bit_members(fr[b] & fr[d] & one[a]):
                    sign = negative(a, b) ^ negative(b, c) ^ negative(c, d) ^ negative(d, a)
                    inner = sum(w * group.bit_count() for w, group in zip(
                                weights4, layers((a, b, c, d), one, fr, classes)))
                    tot += -inner if sign else inner
    return (classes // 2) * den**2 * tot


def evaluate(data):
    bits = data["bits"]
    require(type(bits) is int and 1 <= bits <= 8, "invalid group dimension")
    classes = 1 << bits

    def support(key):
        row = data[key]
        require(type(row) is list and all(type(x) is int and 0 <= x < classes for x in row),
                "invalid offset")
        require(len(set(row)) == len(row), "repeated offset")
        return set(row)

    solid = support("ones")
    fractional = support("fractional")
    require(not solid & fractional, "overlapping offsets")
    den, p, amp = (data[k] for k in ("denominator", "numerator", "amplitude"))
    require(all(type(x) is int for x in (den, p, amp)) and
            0 < p < den <= 10**15 and 0 <= amp <= min(p, den-p), "invalid weight or lift")
    cut, pairs = data["cut"], data["bilinear"]
    require(type(cut) is int and 0 < cut < classes and type(pairs) is list and len(pairs) <= 8
            and all(type(row) is list and len(row) == 2 and
                    all(type(x) is int and 0 <= x < classes for x in row) for row in pairs),
            "invalid lift orientation")
    if amp:
        require(len(fractional) <= 32 and all((x & cut).bit_count() & 1 for x in fractional),
                "fractional edges must cross the cut")
    blue = set(range(classes)) - solid - fractional
    fr = table_mask(classes, fractional)
    count = 0
    for unit, numer in [(solid, p), (blue, den - p)]:
        one = table_mask(classes, unit)
        weights = [den if x in unit else numer if x in fractional else 0
                   for x in range(classes)]
        count += base_density(weights, den, numer, one, fr, classes)
        if amp:
            # The spin average keeps only Eulerian graphs. A bipartite
            # simple graph on five vertices with positive even degrees
            # can only be a four-cycle. K5 has 15 such cycles.
            count += 15 * amp**4 * lift_term(one, fr, unit, den, numer, cut, pairs, classes)
    if not 0 < count <= classes**5 * den**10:
        raise ValueError("invalid graphon density")
    return Fraction(count, classes**5 * den**10)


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
