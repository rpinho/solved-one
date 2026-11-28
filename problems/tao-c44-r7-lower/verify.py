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


from collections import defaultdict


def polynomial(data):
    raw, den = data["terms"], data["denominator"]
    if not (type(den) is int and 1 <= den <= 2**100 and type(raw) is list and 1 <= len(raw) <= 4096):
        raise ValueError("invalid polynomial size")
    terms = {}
    used = 0
    degree = 0
    for mask, coefficient in raw:
        if not (type(mask) is int and 0 <= mask < 2**512 and mask.bit_count() <= 7
                and type(coefficient) is int and 0 < abs(coefficient) <= den
                and mask not in terms):
            raise ValueError("invalid Fourier monomial")
        used |= mask
        degree = max(degree,mask.bit_count())
        terms[mask] = coefficient
    square = defaultdict(int)
    prior = []
    for a,w in terms.items():
        square[0] += w*w
        for b,v in prior:
            square[a^b] += 2*w*v
        prior.append((a,w))
    if square[0] != den*den or any(mask and x for mask,x in square.items()):
        raise ValueError("polynomial does not square to one")
    return degree, used


def check(node, depth, budget):
    budget[0] -= 1
    if budget[0] < 0 or depth > 7:
        raise ValueError("expression too large")
    if node["kind"] == "poly":
        return polynomial(node)
    if node["kind"] == "variable":
        index = node["index"]
        if type(index) is not int or not 0 <= index < 512:
            raise ValueError("invalid sign variable")
        return 1, 1 << index
    if node["kind"] != "select":
        raise ValueError("unknown expression")
    a,b = node["selectors"]
    if any(type(x) is not int or not 0 <= x < 512 for x in (a,b)) or a == b:
        raise ValueError("selector variables must differ")
    left,lmask = check(node["left"],depth+1,budget)
    right,rmask = check(node["right"],depth+1,budget)
    mask = 1 << a | 1 << b
    if not lmask or not rmask or lmask & rmask or mask & (lmask | rmask):
        raise ValueError("selector requires disjoint nonconstant branches")
    return 1+max(left,right), mask|lmask|rmask


def evaluate(data):
    degree, used = check(data,1,[512])
    if degree > 7:
        raise ValueError("degree exceeds seven")
    return used.bit_count()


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
