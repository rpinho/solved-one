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


def check_condition(condition, message):
    if not condition:
        raise ValueError(message)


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

def a(q):
    q=F(q)
    return Interval(q)


class Jet:
    def __init__(self,x,u=0,w=0,uw=0):
        self.c=tuple(t if isinstance(t,Interval) else Interval(t) for t in [x,u,w,uw])
    @staticmethod
    def j(x):return x if isinstance(x,Jet) else Jet(x)
    def __add__(self,o):
        o=self.j(o);return Jet(*(x+y for x,y in zip(self.c,o.c)))
    __radd__=__add__
    def __neg__(self):return Jet(*(-x for x in self.c))
    def __sub__(self,o):return self+-self.j(o)
    def __rsub__(self,o):return self.j(o)+-self
    def __mul__(self,o):
        o=self.j(o);x,u,w,m=self.c;y,v,z,n=o.c
        return Jet(x*y,u*y+x*v,w*y+x*z,m*y+u*z+w*v+x*n)
    __rmul__=__mul__
    def inv(self):
        x,u,w,m=self.c
        check_condition(x>0 or x<0, 'uncertified denominator')
        return Jet(1/x,-u/x**2,-w/x**2,2*u*w/x**3-m/x**2)
    def __truediv__(self,o):return self*self.j(o).inv()
    def __rtruediv__(self,o):return self.j(o)*self.inv()
    def __pow__(self,n):
        check_condition(isinstance(n,int) and n>=0, 'expected nonnegative integer exponent')
        out=Jet(1)
        for _ in range(n):out=out*self
        return out
    def sqrt(self):
        x,u,w,m=self.c
        check_condition(x>0, 'uncertified analytic square-root branch')
        y=x.sqrt()
        return Jet(y,u/(2*y),w/(2*y),m/(2*y)-u*w/(4*y**3))


Z=a('4/27');D0=a('27/16')
def A(v):
    v=Jet.j(v)
    p2=Z*v-Z**2*(1+v)-Z**2*v*(1+v)
    p1=-v+Z*(1+2*v+v**2)+Z**2*(1+v)*D0
    p0=v-Z*(1+v)*D0
    disc=p1**2-4*p2*p0
    check_condition(disc.c[0]>0, 'discriminant must be positive')
    return -2*p0/(p1+disc.sqrt())
def g(x):return Z**2*x**2/(1-Z*x)
def ka(v):return 1-3*Z-Z*v-Z/v
def roots(u):
    b=1-Z*(2+u)
    d=(b**2-4*Z**2).sqrt()
    return 2*Z/(b+d),(b+d)/(2*Z)
def FF(u,v):
    r,rp=roots(u)
    return 1/(Z*(1+r)*(rp-v))
def RR(x,y):return Z**2*(x+y-Z*x*y)/((1-Z*x)*(1-Z*y))
def kernel(u,v):return ka(v)-RR(A(v),FF(u,v))


def verify_mean(c):
    global Z,D0
    Z=a('4/27');D0=a('27/16')
    check_condition(3*F(4,27)*F(2187,16)*F(4,9)==27, 'inconsistent normalization constants')
    check_condition(F(c['markov_threshold'])==F(1,10), 'incorrect Markov threshold')
    lo,hi=map(F,[c['root_lower'],c['root_upper']])
    check_condition(F(1,3)<lo<hi<F(2,5), 'root interval outside the required range')
    r=Interval(lo, hi)
    check_condition(kernel(Jet(0),Jet(a(lo))).c[0]<0, 'lower root endpoint has the wrong sign')
    check_condition(kernel(Jet(0),Jet(a(hi))).c[0]>0, 'upper root endpoint has the wrong sign')
    kv=kernel(Jet(0,1),Jet(r,0,1))
    check_condition(kv.c[2]>0, 'quadratic kernel coefficient must be positive')
    ru=-kv.c[1]/kv.c[2]
    root=Jet(r,ru)
    u=Jet(0,1)
    # Corrected Rouché normalization proves selection of the formal root.
    vmax=Z*(1+16*Z)
    check_condition(vmax<a('1/2'), 'kernel parameter exceeds one half')
    CA=A(Jet(vmax)).c[0]
    CF=FF(Jet(1),Jet(vmax)).c[0]
    check_condition(Z*CA<1 and Z*CF<1, 'series bound outside convergence range')
    CR=(CA+CF-Z*CA*CF)/((1-Z*CA)*(1-Z*CF))
    rouche=(1+16*Z)*(3+Z*(1+16*Z)+CR*Z)
    check_condition(rouche<16, 'Rouche bound must be below 16')
    check_condition(abs(r-Z)<16*Z**2, 'root enclosure exceeds the quadratic error bound')
    v1,_=roots(u)
    s0=v1*g(A(v1))/(Z*(1+v1))
    t0=root*g(FF(u,root))/(Z*(1+root))
    W=Jet(a('1/2'),0,1)
    aw=(1+W)**2
    f=FF(u,W)
    S=(g(aw)-Z*(1+W)*s0/W)/(ka(W)+Z-u*Z)
    R=RR(aw,f)
    T=(g(f)-Z*(1+W)*t0/W)/(ka(W)-R)
    V=S*Z**2/((1-Z*aw)**2*(1-Z*f))
    P=W*(S*R+T*V)/(Z*(1+W))
    mu1=4*P.c[2]/27
    mu2=4*P.c[3]/27
    check_condition(mu2>0 and mu2<a(c['markov_threshold']), 'second moment outside the Markov bound')


class Dual:
    def __init__(self, x, d=0):
        self.x = x if isinstance(x, Interval) else Interval(x)
        self.d = d if isinstance(d, Interval) else Interval(d)
    @staticmethod
    def coerce(x):
        return x if isinstance(x, Dual) else Dual(x)
    def __add__(self, other):
        o = self.coerce(other)
        return Dual(self.x+o.x,self.d+o.d)
    __radd__ = __add__
    def __neg__(self):
        return Dual(-self.x,-self.d)
    def __sub__(self, other):
        return self+-self.coerce(other)
    def __rsub__(self, other):
        return self.coerce(other)+-self
    def __mul__(self,other):
        o = self.coerce(other)
        return Dual(self.x*o.x,self.x*o.d+self.d*o.x)
    __rmul__ = __mul__
    def __truediv__(self, other):
        o=self.coerce(other)
        return Dual(self.x/o.x,(self.d*o.x-self.x*o.d)/(o.x*o.x))
    def __rtruediv__(self,other):
        return self.coerce(other)/self
    def __pow__(self, n):
        check_condition(isinstance(n,int) and n >= 0, 'expected nonnegative integer exponent')
        if n==0:return Dual(1)
        return Dual(self.x**n,n*self.x**(n-1)*self.d)


def ball(q):
    q=Fraction(q)
    return Interval(q)


def functions(z, q):
    s=(1-4*z).sqrt()
    q=Dual(q,1)
    D=2-q+q*s
    h0=2/D
    h2=(q**2*(3*s**5-9*s**4+10*s**3-6*s**2+3*s-1)+2*q*(9*s**4-16*s**3+6*s**2+1)+32*s**3)/(4*s**3*D**3)
    h3=(q**3*(5*s**8-20*s**7+32*s**6-28*s**5+18*s**4-12*s**3+8*s**2-4*s+1)+4*q**2*(10*s**7-29*s**6+30*s**5-15*s**4+6*s**3-3*s**2+2*s-1)+4*q*(29*s**6-48*s**5+15*s**4+3*s**2+1)+128*s**5)/(8*s**5*D**4)
    return {0:h0,2:h2,3:h3}




def evaluate(data):
    c, mc = data['profile_certificate'], data['mean_certificate']
    verify_mean(mc)
    alpha,beta,cap,aup,ain,binp=map(F,[c[k] for k in ['alpha','beta','two_leaf_cap','leaf_upper_input','leaf_lower_input','empty_lower_input']])
    check_condition(0<alpha<ain<F(5,9)<aup<1, 'invalid leaf density inputs')
    check_condition(0<beta<binp<F(5,27), 'invalid empty-leaf density inputs')
    check_condition(F(mc['markov_threshold'])+2*(aup-alpha)<cap, 'two-leaf cap is too small')
    f={0:beta,1:(3-4*alpha-3*beta-cap)/2,2:cap,3:(2*alpha+beta-1-cap)/2}
    check_condition(all(x>0 for x in f.values()), 'profile masses must be positive')
    check_condition(c['profile']=={str(j):str(x) for j,x in f.items()}, 'submitted profile disagrees with derived masses')
    check_condition(sum(f.values())==1-alpha, 'profile mass sum disagrees with leaf density')
    check_condition(sum(j*x for j,x in f.items())==alpha, 'profile first moment disagrees with leaf density')
    z,k,q0,q1,q2,lam=map(F,[c[t] for t in ['z','kappa','q0','q1','q2','lambda']])
    check_condition(0<lam and z*lam<=1, 'growth claim outside reciprocal bound')
    check_condition(0<z<F(1,4) and k>0 and 0<q1<q0<q2, 'invalid saddle parameters')
    Z,K=ball(z),ball(k)
    s=(1-4*Z).sqrt();Q=(1-s)/2
    check_condition(ball(q2)*Q<1, 'upper saddle input outside convergence range')
    def B(q):
        h=functions(Z,q)
        h[1]=h[0]+Dual(Z)*Dual(q,1)*h[0]**2/s
        check_condition(all(x.x>0 for x in h.values()), 'generating function must be positive')
        val=-K*q.log()+sum(ball(f[j])*h[j].x.log() for j in f)
        slope=-K+sum(ball(f[j])*q*h[j].d/h[j].x for j in f)
        return val,slope
    b1,d1=B(ball(q1));b2,d2=B(ball(q2))
    check_condition(d1<0 and d2>0, 'saddle derivative signs do not bracket a root')
    b,d=B(ball(q0))
    rad=abs((ball(q1)/ball(q0)).log())+abs((ball(q2)/ball(q0)).log())
    lower=b-abs(d)*rad
    phi=2*(27*Z/4).log()+2*lower-K*Q.log()
    check_condition(phi>0, 'nonpositive target exponent')
    return lam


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
