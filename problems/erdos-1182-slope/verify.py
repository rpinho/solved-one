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

"""Intervals with finite-decimal rational endpoints."""
from decimal import Context, Decimal, ROUND_CEILING, ROUND_FLOOR, ROUND_HALF_EVEN
from fractions import Fraction as F
from functools import lru_cache

DOWN = Context(prec=24, rounding=ROUND_FLOOR)
UP = Context(prec=24, rounding=ROUND_CEILING)
NEAR = Context(prec=24, rounding=ROUND_HALF_EVEN)


@lru_cache(maxsize=65536)
def elementary(op, x):
    # Decimal exp, ln, and sqrt are correctly rounded to nearest. Moving
    # one representable endpoint on either side rigorously encloses the value.
    y = getattr(NEAR,op)(x)
    return DOWN.next_minus(y), UP.next_plus(y)


class DecInterval:
    __slots__ = ("lo", "hi")

    def __init__(self,x):
        if type(x) is F:
            n,d = Decimal(x.numerator), Decimal(x.denominator)
            self.lo,self.hi=DOWN.divide(n,d),UP.divide(n,d)
        else:
            self.lo=self.hi=Decimal(x)

    @classmethod
    def raw(cls,lo,hi):
        a = object.__new__(cls)
        a.lo,a.hi=lo,hi
        return a

    @classmethod
    def cast(cls,x):
        return x if isinstance(x,cls) else cls(x)

    def union(self,x):
        return self.raw(min(self.lo,x.lo), max(self.hi,x.hi))

    def __add__(self,x):
        x=self.cast(x)
        return self.raw(DOWN.add(self.lo,x.lo),UP.add(self.hi,x.hi))

    __radd__=__add__

    def __sub__(self,x):
        x=self.cast(x)
        return self.raw(DOWN.subtract(self.lo,x.hi),UP.subtract(self.hi,x.lo))

    def __rsub__(self,x):
        return self.cast(x)-self

    def __neg__(self):
        return self.raw(self.hi.copy_negate(),self.lo.copy_negate())

    def __mul__(self,x):
        x=self.cast(x)
        if self.lo >= 0:
            if x.lo >= 0:
                return self.raw(DOWN.multiply(self.lo,x.lo),UP.multiply(self.hi,x.hi))
            if x.hi <= 0:
                return self.raw(DOWN.multiply(self.hi,x.lo),UP.multiply(self.lo,x.hi))
        elif self.hi <= 0 and x.hi <= 0:
            return self.raw(DOWN.multiply(self.hi,x.hi),UP.multiply(self.lo,x.lo))
        pairs = [(a,b) for a in (self.lo,self.hi) for b in (x.lo,x.hi)]
        return self.raw(min(DOWN.multiply(a,b) for a,b in pairs),
                        max(UP.multiply(a,b) for a,b in pairs))

    __rmul__=__mul__

    def __truediv__(self,x):
        x=self.cast(x)
        if x.lo <= 0 <= x.hi:
            raise ValueError("interval denominator meets zero")
        if self.lo >= 0 and x.lo > 0:
            return self.raw(DOWN.divide(self.lo,x.hi),UP.divide(self.hi,x.lo))
        one=Decimal(1)
        return self*self.raw(DOWN.divide(one,x.hi),UP.divide(one,x.lo))

    def __rtruediv__(self,x):
        return self.cast(x)/self

    def __pow__(self,n):
        if type(n) is not int or not 0 <= n <= 32:
            raise ValueError("bounded integer exponent required")
        if n == 0:
            return self.cast(1)

        def positive_power(x, context):
            value = Decimal(1)
            y = x
            count = n
            while count:
                if count & 1:
                    value = context.multiply(value,y)
                count >>= 1
                if count:
                    y = context.multiply(y,y)
            return value

        def lower(x):
            if x >= 0 or not n%2:
                return positive_power(x.copy_abs(),DOWN)
            return positive_power(x.copy_abs(),UP).copy_negate()

        def upper(x):
            if x >= 0 or not n%2:
                return positive_power(x.copy_abs(),UP)
            return positive_power(x.copy_abs(),DOWN).copy_negate()

        if self.lo >= 0 or n%2:
            return self.raw(lower(self.lo),upper(self.hi))
        hi = max(self.lo.copy_abs(),self.hi.copy_abs())
        lo = Decimal(0) if self.hi >= 0 else self.hi.copy_abs()
        return self.raw(lower(lo),upper(hi))

    def __lt__(self,x):
        return self.hi < self.cast(x).lo

    def __gt__(self,x):
        return self.lo > self.cast(x).hi

    def is_finite(self):
        return self.lo.is_finite() and self.hi.is_finite()

    def upper(self):
        return self.raw(self.hi,self.hi)

    def max(self,x):
        return self.raw(max(self.lo,x.lo),max(self.hi,x.hi))

    def log(self):
        if self.lo <= 0:
            raise ValueError("logarithm interval domain")
        return self.raw(elementary("ln",self.lo)[0],elementary("ln",self.hi)[1])

    def exp(self):
        return self.raw(elementary("exp",self.lo)[0],elementary("exp",self.hi)[1])

    def sqrt(self):
        if self.lo < 0:
            raise ValueError("square root interval domain")
        lo = elementary("sqrt",self.lo)[0] if self.lo else Decimal(0)
        return self.raw(lo,elementary("sqrt",self.hi)[1])

from collections import Counter
from itertools import product
import base64
import zlib
from math import gcd
arb=DecInterval
N0 = 450000
GRID = 10485760000
SCALE = 10**12
CAP = GRID * 4001 // 10000
GAP = GRID * 3 // 20
TARGET = F(-3, 2000)
ALOW = F(1, 10)
AHIGH = ALOW + F(19, 10 * N0)
DMIN, DMAX = 10 - AHIGH, 10 - ALOW
CASES = ("naive_ab", "case1", "case2")
BLUE = [(i, j) for i in range(5) for j in range(i + 1, 5) if (j - i) in (2, 3)]


class Failure(ValueError):
    pass


def check(condition, message):
    if not condition:
        raise Failure(message)


def real(q):
    return DecInterval(q)


def maximum(values):
    # Comparing rounded balls directly can discard an overlapping upper endpoint.
    endpoints = []
    for v in values:
        check(v.is_finite(), "nonfinite rate candidate")
        endpoints.append(v.upper())
    return max(endpoints, key=lambda a:a.hi)


def integer(v):
    return type(v) is int


def bad_number(token):
    raise Failure(f"noninteger JSON token {token}")


def validate_header(d, case):
    spec = dict(format=3, model="bidegree_9_10", c_num=SLOPE.numerator, c_den=SLOPE.denominator, n0=N0,
                case=case, root=[[0] * 5, [CAP] * 5], grid=GRID, tilt_scale=SCALE,
                claim=int(TARGET * SCALE))
    for key, expected in spec.items():
        check(type(d[key]) is type(expected) and d[key] == expected, f"header {key}")


def walk(records):
    stack = [((0,) * 5, (CAP,) * 5)]
    for index, rec in enumerate(records):
        check(bool(stack), "trailing tree record")
        lo, hi = stack.pop()
        if rec[0] != "S":
            yield index, rec, lo, hi
            continue
        check(len(rec) == 3, "split shape")
        _, axis, cut = rec
        check(integer(axis) and 0 <= axis < 5 and integer(cut)
              and lo[axis] < cut < hi[axis], "split outside parent")
        lower_hi, upper_lo = list(hi), list(lo)
        lower_hi[axis] = upper_lo[axis] = cut
        stack.extend([(tuple(upper_lo), hi), (lo, tuple(lower_hi))])
    check(not stack, "missing tree record")


# Each triple means a[i] >= a[j] + gap, in units of 1/GRID.
A = [(0, 1, 0)] + [(1, j, 0) for j in (2, 3, 4)]
TOP = [(i, j, 0) for i in (0, 2) for j in (1, 3, 4)] + [(3, 4, 0)]
B0, B2 = (TOP + [(3, i, -GAP)] for i in (0, 2))
C = TOP + [(0, 3, GAP), (2, 3, GAP)]


def contract(lo, hi, inequalities):
    l, h = list(lo), list(hi)
    while True:
        old = (tuple(l), tuple(h))
        for i, j, gap in inequalities:
            l[i] = max(l[i], l[j] + gap)
            h[j] = min(h[j], h[i] - gap)
        low_sum, high_sum = sum(l), sum(h)
        if low_sum > GRID or high_sum < GRID or any(x > y for x, y in zip(l, h)):
            return None
        for i in range(5):
            l[i] = max(l[i], GRID - high_sum + h[i])
        # Use the updated lower endpoints for the complementary upper bounds.
        low_sum = sum(l)
        for i in range(5):
            h[i] = min(h[i], GRID - low_sum + l[i])
        if old == (tuple(l), tuple(h)):
            return old


def vertices(lo, hi):
    points = set()
    for free in range(5):
        others = [i for i in range(5) if i != free]
        for ends in product(*[(lo[i], hi[i]) for i in others]):
            rest = GRID - sum(ends)
            if lo[free] <= rest <= hi[free]:
                points.add(ends[:free] + (rest,) + ends[free:])
    return sorted(points)


def tangent(u):
    check(0 < u < 1, "tangent outside (0,1)")
    p = real(u)
    q = 1 - p
    hit = 1 - q**10
    slope = 10 * q**9 / hit
    return slope, hit.log() - slope * p


def rho(a):
    return real(F(1, 9) if a <= AHIGH else a / (10 * a - AHIGH))


def dual(points, weights, eta, s03, s02, linear):
    t = [real(F(i, SCALE)) for i in weights]
    z = sum(x*x for x in t)
    for i, j in BLUE:
        s = {(0, 3): s03, (0, 2): s02}.get((i, j), 1)
        z += 2 * t[i] * t[j] * s
    alpha = real(ALOW).union(real(AHIGH))
    degree = 10 - alpha
    base = alpha * alpha.log() + (1-alpha)*(1-alpha).log() + degree*z.log()/2 - eta*alpha
    columns = []
    for i, ti in enumerate(t):
        dt = degree*ti
        kfactor = dt * (eta-1).exp()
        column = {}
        for coordinate in {v[i] for v in points}:
            if coordinate == 0:
                column[0] = arb(0)
                continue
            a = real(F(coordinate, GRID))
            k = kfactor / a
            radical = ((8+k)**2 + 36).sqrt()
            y = 18 / (8+k+radical)
            xi = 2*k / (10+k+radical)
            column[coordinate] = a * (9*a.log() + 10*((9+y)/dt).log()
                                      - y.log() + xi + linear[i])
        columns.append(column)
    return base + maximum(sum(col[x] for col, x in zip(columns, v)) for v in points)


def divergence(x, b):
    def term(p, q):
        return real(p)*(real(p/q)).log() if p else arb(0)
    return term(x, b) + term(1-x, 1-b)


def kl_distance(left, right, mass):
    nearest = min(max(mass, left), right)
    return divergence(2*nearest, 2*mass) if nearest != mass else arb(0)


def hot(d, p, q, w):
    extra = (w-1)*p
    return (1+extra)**d - (1-q+extra)**d + (1-q)**d - (1-p)**d


def case_two(base, weights, pars, low, high, tally):
    cut0, cut4, ref = pars
    u = F(ref, SCALE)
    slope, intercept = tangent(u)
    w = (slope*rho(low[0])).exp()
    z = sum(t*t for t in weights) + 2*sum(weights[i]*weights[j] for i, j in BLUE)
    min_row = max(9*low[2], 10*low[2]-AHIGH)
    max_row = [min(10*a, 9*a+1-ALOW) for a in high]
    bounds, axes = [], []
    for j, raw in ((0, cut0), (4, cut4)):
        cut = F(raw, GRID)
        check(0 < cut < F(1, 2), "binary cutoff domain")
        b = F(weights[2]*weights[j], z)
        if cut < min(max_row[2], max_row[j])/DMIN:
            check(cut > b, "tail cutoff below reference")
            bounds.append(base - real(DMIN/2)*divergence(2*cut, 2*b))
            tally[f"KL tail 2-{j}"] += 1
        else:
            tally[f"empty tail 2-{j}"] += 1
        cells = []
        for k in range(8):
            left, right = k*cut/8, (k+1)*cut/8
            cells.append((real(min(1, DMAX*right/min_row)), kl_distance(left, right, b)))
        axes.append(cells)
    offset = base + real(low[0])*intercept
    for p, dp in axes[0]:
        for q, dq in axes[1]:
            m = hot(10, p, q, w)
            check(m > 0, "hot polynomial log domain")
            tally["KL cells"] += 1
            logm = m.log()
            # Arb endpoints only; both products are valid candidates.
            gain = maximum([real(low[2])*logm, real(high[2])*logm])
            bounds.append(offset + gain - real(DMIN/2)*dp.max(dq))
    return maximum(bounds)


def leaf_rate(rec, case, lo, hi, tally):
    tag = rec[0]
    boxes = [b for r in ((A, B0, B2) if case == "naive_ab" else (C,))
             if (b := contract(lo, hi, r)) is not None]
    if tag == "X":
        check(len(rec) == 1 and not boxes, "feasible box labelled empty")
        return None
    check(tag == "N" or (case, tag) in (("case1", "C1"), ("case2", "C2")), "leaf type")
    check(len(rec) == (6 if tag == "C2" else 5), "leaf arity")
    check(integer(rec[-1]) and rec[-1] == TARGET*SCALE, "leaf pass line")
    weights, eta_code = rec[1:3]
    check(len(weights) == 5 and all(integer(v) and v > 0 for v in weights), "tilt domain")
    check(integer(eta_code), "multiplier")
    eta = real(F(eta_code, SCALE))
    if tag != "N":
        params = rec[-2]
        check(len(params) == 3 and all(map(integer, params)), "occupancy parameter shape")
    values = []
    for l, h in boxes:
        points = vertices(l, h)
        check(bool(points), "empty sliced box")
        low, high = [[F(x, GRID) for x in side] for side in (l, h)]
        linear = [arb(0)]*5
        s03 = s02 = arb(1)
        if tag == "C1":
            (b1, g1), (b2, g2), (b3, g3) = [tangent(F(u, SCALE)) for u in params]
            s03 = (rho(low[0])*b1).exp()
            s02 = (rho(low[0])*b2 + rho(low[2])*b3).exp()
            linear[0], linear[2] = g1+g2, g3
        tally["slice vertices"] += len(points)
        value = dual(points, weights, eta, s03, s02, linear)
        if tag == "C2":
            value = case_two(value, weights, params, low, high, tally)
        values.append(value)
    return maximum(values) if values else None


def verify_one(rec, case, lo, hi, tally=None):
    value = leaf_rate(rec, case, lo, hi, Counter() if tally is None else tally)
    check(value is None or (value.is_finite() and value < real(TARGET)),
          "rate misses cutoff")
    return value


def finite_bound(n):
    poly = 30 * 3**9 * (n+1)**8 * (10*n+1)**11 * (200*n)**19
    logb = arb(poly).log() + real(TARGET*n)
    b = arb(poly) * real(TARGET*n).exp()
    ratio = arb(1).exp() * (real(F(50, 49))**9 / 2**7).sqrt()
    disconnected = ratio / (1-ratio)
    total = b + disconnected
    derivative = real(F(38, n) + TARGET)
    check(ratio < 1 and total < real(F(3574, 10000)), "finite probability exceeds budget")
    check(logb < -41 and b < real(F(2, 10**18)) and derivative < 0, "finite threshold")
    return dict(logB=logb, B=b, rho=ratio, disconnected=disconnected,
                total=total, derivative_upper=derivative)



def unpack(text):
    decoder = zlib.decompressobj(wbits=31)
    raw = decoder.decompress(base64.b64decode(text,validate=True),6_000_000)
    check(decoder.eof and not decoder.unused_data, "incomplete or oversized tree")
    return json.loads(raw,parse_float=bad_number,parse_constant=bad_number)


def evaluate(data):
    global ALOW,AHIGH,DMIN,DMAX,SLOPE
    ALOW=F(data["degree9_fraction"])
    check(F(1,10)<=ALOW<=F(19,100), "unsupported degree fraction")
    AHIGH=ALOW+(F(2)-F(gcd(ALOW.numerator,2*ALOW.denominator),ALOW.denominator))/N0
    DMIN,DMAX=10-AHIGH,10-ALOW
    SLOPE=DMAX/2
    check(DMIN>F(49,5) and F(2,5)+F(3,5*N0)<F(CAP,GRID)
          and F(3*N0,20)>38, "finite side condition")
    finite_bound(N0)
    docs = data["trees"]
    check(type(docs) is dict and set(docs)==set(CASES), "tree coverage cases")
    # A header is checked against the exact degree fraction before leaves
    # are interpreted under that degree interval.
    for case in CASES:
        doc=unpack(docs[case])
        validate_header(doc,case)
        records=doc["records"]
        check(type(records) is list and 1<=len(records)<=25_000,"proof tree size")
        tally=Counter()
        for _, rec, lo, hi in walk(records):
            verify_one(rec,case,lo,hi,tally)
    return SLOPE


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
