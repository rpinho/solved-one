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


from fractions import Fraction

def evaluate(data):
    d, v = data["denominator"], data["values"]
    if not (type(d) is int and 1 <= d <= 2**60 and type(v) is list and
            2 <= len(v) <= 120_000 and all(type(x) is int and 0 <= x <= d for x in v)):
        raise ValueError("invalid step-function values")
    n = len(v)
    if 2 * sum(v) != n*d:
        raise ValueError("step function must have integral one")
    width = ((n*d*d).bit_length() + 7)//8
    left = int.from_bytes(b"".join(x.to_bytes(width, "little") for x in v), "little")
    right = int.from_bytes(b"".join((d-x).to_bytes(width, "little") for x in v[::-1]), "little")
    raw = (left*right).to_bytes(width*(2*n-1), "little")
    coeffs = [int.from_bytes(raw[i:i+width], "little") for i in range(0,len(raw),width)]
    lag = max(range(2*n-1), key=coeffs.__getitem__)
    shift = lag - n + 1
    check = sum(v[i]*(d-v[i-shift]) for i in range(max(0,shift),min(n,n+shift)))
    if check != coeffs[lag] or sum(coeffs) != sum(v)*(n*d-sum(v)):
        raise ValueError("convolution reconciliation failed")
    return Fraction(2*check,n*d*d)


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
