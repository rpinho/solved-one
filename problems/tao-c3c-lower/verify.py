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

"""Outward-rounded dyadic interval arithmetic, with rational series for log."""
from fractions import Fraction as F
from functools import cache
from math import isqrt

SCALE = 1 << 280


class Interval:
    __slots__ = ("lo", "hi")

    def __init__(self, value=0, upper=None):
        lo = F(value) * SCALE
        hi = lo if upper is None else F(upper) * SCALE
        self.lo = lo.numerator // lo.denominator
        self.hi = -((-hi.numerator) // hi.denominator)
        if self.lo > self.hi:
            raise ValueError("reversed interval")

    @classmethod
    def raw(cls, low, high):
        obj = object.__new__(cls)
        obj.lo, obj.hi = low, high
        return obj

    @classmethod
    def cast(cls, x):
        return x if isinstance(x, cls) else cls(x)

    def __add__(self, x):
        if not isinstance(x, (int, F, Interval)):
            return NotImplemented
        x = self.cast(x)
        return self.raw(self.lo + x.lo, self.hi + x.hi)

    __radd__ = __add__

    def __neg__(self):
        return self.raw(-self.hi, -self.lo)

    def __sub__(self, x):
        if not isinstance(x, (int, F, Interval)):
            return NotImplemented
        return self + -self.cast(x)

    def __rsub__(self, x):
        return -self + x

    def __mul__(self, x):
        if not isinstance(x, (int, F, Interval)):
            return NotImplemented
        x = self.cast(x)
        ends = [a*b for a in (self.lo, self.hi) for b in (x.lo, x.hi)]
        return self.raw(min(ends) // SCALE, -(-max(ends) // SCALE))

    __rmul__ = __mul__

    def inverse(self):
        if self.lo <= 0 <= self.hi:
            raise ValueError("interval denominator contains zero")
        return self.raw(SCALE**2 // self.hi, -(-SCALE**2 // self.lo))

    def __truediv__(self, x):
        if not isinstance(x, (int, F, Interval)):
            return NotImplemented
        return self * self.cast(x).inverse()

    def __rtruediv__(self, x):
        return self.inverse() * x

    def __pow__(self, n):
        if type(n) is not int or n < 0:
            raise ValueError("nonnegative integer power required")
        result = Interval(1)
        base = self
        while n:
            if n & 1:
                result = result * base
            n >>= 1
            if n:
                base = base * base
        return result

    def __abs__(self):
        hi = max(-self.lo, self.hi)
        lo = max(0, self.lo, -self.hi)
        return self.raw(lo, hi)

    def __lt__(self, x):
        return self.hi < self.cast(x).lo

    def __gt__(self, x):
        return self.lo > self.cast(x).hi

    def sqrt(self):
        if self.lo < 0:
            raise ValueError("negative interval square-root argument")
        lo, hi = isqrt(self.lo * SCALE), isqrt(self.hi * SCALE)
        return self.raw(lo, hi + (hi**2 < self.hi * SCALE))

    def log(self):
        return self.raw(log_point(self.lo).lo, log_point(self.hi).hi)


def log_series(x):
    # 2*atanh(z) through z**179, followed by a geometric tail bound.
    z = (x - 1) / (x + 1)
    zz = z*z
    p = z
    total = Interval(0)
    for j in range(90):
        total += p / (2*j+1)
        p *= zz
    tail = abs(p / (181 * (1-zz)))
    return 2 * Interval.raw(total.lo-tail.hi, total.hi+tail.hi)


@cache
def log_point(fixed):
    if fixed <= 0:
        raise ValueError("log argument must be positive")
    power = fixed.bit_length() - SCALE.bit_length()
    input = F(fixed, SCALE) / F(2)**power
    return log_series(Interval(input)) + power * LOG2


LOG2 = log_series(Interval(2))


"""Carry-free entropy certificate from the C3c packet."""
from collections import defaultdict


def evaluate(data):
    base, digits, laws = (data[key] for key in ("base", "counts", "laws"))
    if not (type(base) is int and 2 <= base <= 10**10 and
            type(digits) is list and type(laws) is list and 1 <= len(laws) == len(digits) <= 8 and
            all(type(count) is int and 0 < count < 2**640 for count in digits)):
        raise ValueError("invalid digit parameters")
    totals = [Interval(0) for _ in range(5)]
    for count, law in zip(digits, laws):
        points, weights = law["points"], law["weights"]
        if not (type(points) is list and type(weights) is list and 1 <= len(points) == len(weights) <= 250
                and all(type(p) is list and len(p) == 2 and all(type(x) is int for x in p) for p in points)
                and len({x-y for x, y in points}) == len(points)):
            raise ValueError("invalid support or x-y is not injective")
        if not all(type(w) is list and len(w) == 2 and
                   all(type(x) is int and 0 < x < 2**640 for x in w) for w in weights):
            raise ValueError("invalid probability weight")
        qs = [F(*w) for w in weights]
        if sum(qs) != 1:
            raise ValueError("probability weights do not sum to one")
        for i, (a, b) in enumerate(((1, -1), (1, 0), (0, 1), (1, 1), (1, 2))):
            values = defaultdict(F)
            for (x, y), p in zip(points, qs):
                z = a*x + b*y
                if abs(2*z) >= base:
                    raise ValueError("carry-free digit range fails")
                values[z] += p
            entropy = -sum(p * Interval(p).log() for p in values.values())
            totals[i] += F(count, sum(digits)) * entropy
    worst = max(t.hi for t in totals[1:])
    if not (0 < worst and 0 < totals[0].lo):
        raise ValueError("degenerate entropy")
    lower = F(totals[0].lo, worst)
    return F(lower * 10**48 // 1, 10**48)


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
