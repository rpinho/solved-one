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

#!/usr/bin/env python3
"""Check OEIS A270594(ii) at an explicit integer, or verify its first hole.

This program has no imports from the search. For a single n it evaluates the
original form directly, using 8*t+1 to decide if a remainder is triangular.
"""
import argparse
from math import isqrt


N = 1_782_381


def pentagonal_square_times_four(x):
    return (x * (3*x+1))**2


def heptagonal(z):
    return z*(5*z+3)//2


def witnesses(n):
    tested = 0
    answers = []
    # For |x|>=1, |x(3x+1)| >= 2*x*x.
    x_limit = isqrt(isqrt(n)//2)
    # For |z|>=1, z(5z+3)/2 >= z*z.
    for x in range(-x_limit, x_limit+1):
        a = pentagonal_square_times_four(x)
        if a > n:
            continue
        z_limit = isqrt(n-a)
        for z in range(-z_limit, z_limit+1):
            leftover = n-a-heptagonal(z)
            if leftover < 0:
                continue
            tested += 1
            discriminant = 8*leftover+1
            root = isqrt(discriminant)
            if root*root == discriminant:
                y = (root-1)//2
                # y and -1-y produce the same triangular number.
                answers.extend(((x,y,z), (x,-y-1,z)))
    return tested, answers


def first_missing(bound):
    # Independent finite coverage check. Every set is mapped to a Python
    # integer with bit k representing k. Nonnegative indices give all
    # triangular values because T(-1-y) = T(y).
    triangular = sum(1 << (y*(y+1)//2)
                     for y in range(isqrt(2*bound)+1) if y*(y+1)//2 <= bound)
    mask = (1 << (bound+1))-1
    pair = 0
    for z in range(-isqrt(bound),isqrt(bound)+1):
        h = heptagonal(z)
        if h <= bound:
            pair |= (triangular << h) & mask
    all_sums = 0
    limit = isqrt(isqrt(bound)//2)
    for x in range(-limit,limit+1):
        f = pentagonal_square_times_four(x)
        if f <= bound:
            all_sums |= (pair << f) & mask
    missing = mask ^ all_sums
    return (missing & -missing).bit_length()-1 if missing else None, missing.bit_count()


def check_literal():
    # For these two displayed formulas, every nonzero y gives a contribution
    # of at least 3, and every |z|>=1 contributes at least 1. Enumerate the
    # full possible range using the respective expression and a safe bound.
    for n, mode in ((2,1), (4,2)):
        def f(y):
            pent = y*(3*y+1)//2
            return pent*pent+2*pent if mode == 1 else 2*pent*pent+y*(y+1)//2
        got = [(y,z) for y in range(-n,n+1) for z in range(-n,n+1)
               if f(y)+z*(3*z+2) == n]
        if got:
            raise SystemExit(f'Literal clause {mode} has a witness {got}')
        print(f'Literal clause {mode}: {n}, zero representations')



def evaluate(data):
    holes = data["holes"]
    if (type(holes) is not list or not holes or len(holes) > 10_000
            or not all(type(n) is int and 1 <= n <= 5_000_000 for n in holes)
            or holes != sorted(set(holes))):
        raise ValueError("expected increasing positive candidate omissions")
    bound = holes[-1]
    triangular = sum(1 << (y*(y+1)//2)
                     for y in range(isqrt(2*bound)+1) if y*(y+1)//2 <= bound)
    mask = (1 << (bound+1))-1
    pair = 0
    for z in range(-isqrt(bound), isqrt(bound)+1):
        h = heptagonal(z)
        if h <= bound:
            pair |= (triangular << h) & mask
    seen = 0
    limit = isqrt(isqrt(bound)//2)
    for x in range(-limit, limit+1):
        f = pentagonal_square_times_four(x)
        if f <= bound:
            seen |= (pair << f) & mask
    actual = mask ^ seen
    if actual != sum(1 << n for n in holes):
        raise ValueError("these are not exactly the omissions through the cutoff")
    return len(holes)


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
