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

"""Checker B: standard-library rational log series and Robbins factorial bounds.
No Arb, mpmath, gamma implementation, or code from discovery/Checker A.
"""
from fractions import Fraction as F
import json,pathlib,sys,os,shutil
N=44

def add(x,y):return x[0]+y[0],x[1]+y[1]
def neg(x):return -x[1],-x[0]
def sub(x,y):return add(x,neg(y))
def scale(x,q):return (x[0]*q,x[1]*q) if q>=0 else (x[1]*q,x[0]*q)

def log_range(x):
 x=F(x)
 if x<=0:raise ValueError('log domain')
 if x<1:return neg(log_range(1/x))
 e=x.numerator.bit_length()-x.denominator.bit_length()
 u=x/F(1<<e)
 if u<1:e-=1;u*=2
 if not 1<=u<2:raise ValueError('range reduction')
 def small(u):
  z=(u-1)/(u+1);zz=z*z;p=z;s=F(0)
  for j in range(N):s+=2*p/(2*j+1);p*=zz
  return s,s+2*p/((2*N+1)*(1-zz))
 a=small(u);b=small(F(2))
 return add(a,scale(b,e))

def factorial_log(m):
 if type(m)!=int or m<1:raise ValueError('factorial domain')
 # Robbins: sqrt(2 pi) m^(m+1/2) exp(-m) exp(1/(12m+1)) < m!
 #          < same leading term times exp(1/(12m)).
 # 3<pi<7/2 gives a deliberately coarse, independent enclosure of log(2pi).
 base=add(scale(log_range(m),F(2*m+1,2)),(-F(m),-F(m)))
 return base[0]+log_range(6)[0]/2+F(1,12*m+1),base[1]+log_range(7)[1]/2+F(1,12*m)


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

from math import comb, factorial

def e_bounds():
    total = F(1)
    factorial = 1
    for j in range(1, 61):
        factorial *= j
        total += F(1, factorial)
    upper = total + F(1, factorial*61) / (1-F(1,62))
    return total, upper


def evaluate(c):
    kind, claim = c["kind"], certificate_rational(c["claim"])
    e_lo, e_hi = e_bounds()
    if kind == "limit":
        if claim != F("1.20194336847") or not log_range(claim)[1] < 1/(2*e_hi):
            raise ValueError("asymptotic claim does not match the certified limit")
        return claim
    if kind not in ("finite","steiner-sum"):
        raise ValueError("unknown certificate kind")
    n = c["n"]
    side = certificate_rational(c["normalized_side"])
    if (type(n) is not int or not 2 <= n <= 10**20 or n % 2
            or not F(1,10**20) <= side <= 10**20 or not 1 < claim < 10):
        raise ValueError("invalid dimensions or normalized cube side")
    if kind == "steiner-sum":
        if n > 1024:
            raise ValueError("sum certificate needs n at most 1024")
        threshold = n * DecInterval(claim*(1+side)).log()
        volume = DecInterval(factorial(n//2)).log()
        a = DecInterval(side).log()
        scaled_terms = []
        for k in range(0,n+1,2):
            term = DecInterval(F(comb(n,k),factorial(k//2))).log()
            term += volume*F(k,n) + a*(n-k)
            scaled_terms.append((term-threshold).exp())
        if not sum(scaled_terms) > 1:
            raise ValueError("even Steiner terms do not establish the claim")
    else:
        k = c["k"]
        if type(k) is not int or not 0 < k < n or k % 2:
            raise ValueError("invalid even Steiner index")
        theta = F(k,n)
        term = sub(sub(factorial_log(n), factorial_log(k)), factorial_log(n-k))
        term = sub(term, factorial_log(k//2))
        term = add(term, scale(factorial_log(n//2), theta))
        root = sub(add(scale(term, F(1,n)), scale(log_range(side), 1-theta)),
                   log_range(1+side))
        if root[0] <= log_range(claim)[1]:
            raise ValueError("finite witness falls below its claim")
    if log_range(claim)[0] <= 1/(2*e_lo):
        raise ValueError("finite witness must improve the exact asymptotic threshold")
    return claim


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
