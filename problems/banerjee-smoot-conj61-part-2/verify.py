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

B = 5
"""Euler logarithmic-derivative coefficient replay."""
def evaluate(data):
    a, alpha, index, residue = (data[k] for k in ("a", "alpha", "progression_index", "residue"))
    if not (all(type(x) is int for x in (a, alpha, index, residue))
            and abs(a) <= 200 and 1 <= alpha <= 3 and 0 <= index <= 9):
        raise ValueError("progression parameters")
    if (B == 1 and a % 11 not in (3, 5, 7)) or (B == 5 and a % 11 in (1, 3, 5)):
        raise ValueError("inadmissible a")
    modulus = 11**((alpha + 1)//2)
    step = 11**alpha
    n = step * index + (B-a)*pow(24, -1, step) % step
    if not 0 < residue < modulus or n > 8000:
        raise ValueError("coefficient index or claimed residue")
    # (1+q^m)^a=(1−q^(2m))^a/(1−q^m)^a.
    log_derivative = [0]*(n+1)
    for d in range(1,n+1):
        weight = (a+B)*d - (a*d if d % 2 == 0 else 0)
        for j in range(d,n+1,d):
            log_derivative[j] += weight
    series = [1]
    for j in range(1,n+1):
        value = sum(log_derivative[k]*series[j-k] for k in range(1, j+1))
        coefficient, remainder = divmod(value, j)
        if remainder:
            raise ValueError("nonintegral coefficient")
        series.append(coefficient)
    if series[n] % modulus != residue:
        raise ValueError("coefficient disagrees with claimed residue")
    return alpha * 1_000_000 + abs(a)*10 + index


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
