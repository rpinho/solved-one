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

import argparse, gzip, hashlib, itertools, json, math
from fractions import Fraction as F
from pathlib import Path

if not __debug__:
    raise RuntimeError('Exact checks require Python without -O or -OO')

ZERO=F(0)

def check_condition(condition, message):
    if not condition:
        raise ValueError(message)


def dot(a,b): return sum((x*y for x,y in zip(a,b)),ZERO)
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def cross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def det(a,b,c): return dot(cross(a,b),c)
def parse_cyl(c):
    check_condition(len(c['vertices'])==3 and all(len(p)==3 for p in c['vertices']), 'expected three 3D prism vertices')
    check_condition(len(c['axis'])==3, 'expected a three-component axis')
    return ([tuple(map(F,p)) for p in c['vertices']],tuple(map(F,c['axis'])))

def faces(c):
    """Return the two side faces and radial face as a.x<=b.
    Construct from 3D determinants, independently of angular formulas.
    """
    P,v=c; rows=[]
    for i,j,k in [(0,1,2),(2,0,1),(1,2,0)]:
        normal=cross(sub(P[j],P[i]),v); b=dot(normal,P[i])
        sign=dot(normal,P[k])-b
        check_condition(sign!=0, 'Degenerate triangular prism')
        if sign>0: normal=tuple(-x for x in normal); b=-b
        scale=sum(map(abs,normal)); check_condition(scale>0, 'zero supporting plane normal')
        rows.append((tuple(x/scale for x in normal),b/scale))
    return rows

K=[((F(1),ZERO,F(1)),F(1)),((F(-1),ZERO,F(1)),F(1)),((ZERO,F(1),F(-1)),ZERO),((ZERO,F(-1),F(-1)),ZERO)]

def rotation(c):
    ps,v=c
    return ([(-y,x,1-t) for x,y,t in ps],(-v[1],v[0],-v[2]))

def same_cylinder(c,d):
    p,v=c; q,w=d
    return set(p)==set(q) and cross(v,w)==(0,0,0)

def check_geometry(data):
    check_condition(data['format']=='angular-triangles-v1', 'unknown angular triangle format')
    L=list(map(parse_cyl,data['lower'])); U=list(map(parse_cyl,data['upper']))
    n=len(L); check_condition(len(U)==n and n>0, 'upper and lower wedges must have equal positive counts')
    for family,cs in [('lower',L),('upper',U)]:
        previous=None
        for j,(P,v) in enumerate(cs):
            if family=='lower':
                check_condition(P[0]==(0,0,0) and v[0]==1, 'lower wedge origin or axis normalization')
                check_condition(all(p[0]==0 for p in P) and P[1][2]>0 and P[2][2]>0, 'lower wedge vertices outside support plane')
                qs=[p[1]/p[2] for p in P[1:]]
                shifts=[v[1]-q*v[2] for q in qs]
            else:
                check_condition(P[0]==(0,0,1) and v[1]==1, 'upper wedge origin or axis normalization')
                check_condition(all(p[1]==0 for p in P) and P[1][2]<1 and P[2][2]<1, 'upper wedge vertices outside support plane')
                qs=[p[0]/(1-p[2]) for p in P[1:]]
                shifts=[v[0]+q*v[2] for q in qs]
            check_condition(-1<=qs[0]<qs[1]<=1, 'angular wedge interval out of order')
            if j==0: check_condition(qs[0]==-1 and shifts[0]==0, 'first angular wedge has the wrong boundary')
            else: check_condition(previous==(qs[0],shifts[0]), 'Angular supporting planes do not match')
            previous=(qs[1],shifts[1])
        check_condition(previous==(1,0), 'last angular wedge has the wrong boundary')
    for j in range(n):
        check_condition(same_cylinder(rotation(L[j]),U[n-1-j]), 'Rotation symmetry fails')
        check_condition(same_cylinder(rotation(U[j]),L[j]), 'Rotation symmetry fails')
    return L,U

"""Exact duals for the tetrahedron cover, using determinants of integer rows."""
from base64 import b64decode
from itertools import combinations
from math import gcd, isqrt, lcm
import zlib


def integer_row(a, b):
    v = (*a, b)
    den = lcm(*(t.denominator for t in v))
    row = [t.numerator*(den//t.denominator) for t in v]
    div = gcd(*row)
    return tuple(t//div for t in row)


def det3(a, b, c):
    ax, ay, az = a
    bx, by, bz = b
    cx, cy, cz = c
    return ax*(by*cz-bz*cy) + ay*(bz*cx-bx*cz) + az*(bx*cy-by*cx)


def supports(n):
    for j in range(n//2):
        for k in range(j, n-1-j):
            yield j,k
    if n % 2:
        yield n//2, n//2


def supports_bytes(encoded, n):
    bound = (n*n+3)//4
    decoder = zlib.decompressobj()
    result = decoder.decompress(b64decode(encoded, validate=True), bound+1)
    if not decoder.eof or decoder.unused_data or len(result) != bound:
        raise ValueError("incomplete angular pair proof")
    return result


def primitive_faces(c):
    result = []
    for i, (a,b) in enumerate(faces(c)):
        if i == 2:
            row = integer_row(tuple(-v for v in a)+(F(1),), -b)
        else:
            row = integer_row(a+(F(0),), b)
        result.append((row[:3], row[3], row[4]))
    return result


def evaluate(data):
    cover = data["cover"]
    if type(cover["lower"]) is not list or not 1 <= len(cover["lower"]) <= 2048:
        raise ValueError("invalid wedge count")
    lower, upper = check_geometry(cover)
    n = len(lower)
    if any(t.denominator.bit_length() > 250 or t.numerator.bit_length() > 250
           for P,v in lower+upper for t in (*v, *(x for p in P for x in p))):
        raise ValueError("coordinate too large")
    packed = supports_bytes(data["dual_codes"], n)
    indexes = list(combinations(range(10),4))
    K_rows = []
    for a,b in K:
        row = integer_row(a+(F(0),), b)
        K_rows.append((row[:3], row[3], row[4]))
    lf = [primitive_faces(c) for c in lower]
    uf = [primitive_faces(c) for c in upper]
    for code, (j,k) in zip(packed, supports(n)):
        if code >= len(indexes):
            raise ValueError("dual support out of range")
        l,u = lf[j],uf[k]
        rows = (*K_rows, *l[:2], *u[:2], l[2], u[2])
        p, q, r, s = (rows[a] for a in indexes[code])
        # Signed cofactors give an exact relation among the four spatial
        # normals. The coefficient on the LP's margin variable normalizes it.
        a = det3(q[0], r[0], s[0])
        b = -det3(p[0], r[0], s[0])
        c = det3(p[0], q[0], s[0])
        d = -det3(p[0], q[0], r[0])
        normalizer = a*p[1] + b*q[1] + c*r[1] + d*s[1]
        if normalizer < 0:
            a,b,c,d = -a,-b,-c,-d
        if not normalizer or min(a,b,c,d) < 0:
            raise ValueError(f"invalid dual multiplier at pair {j},{k}")
        if a*p[2]+b*q[2]+c*r[2]+d*s[2] > 0:
            raise ValueError(f"dual fails to prove coverage at pair {j},{k}")
    # Round each term outwards at 24 decimal places. Independent summation
    # avoids an unnecessarily large common denominator across wedges.
    scale = 10**24
    high = 0
    for P,v in lower+upper:
        coeff = abs(det(sub(P[1],P[0]),sub(P[2],P[0]),v))/2
        norm = v[0]**2+v[1]**2+2*v[2]**2
        squared = scale**2 * coeff**2 / norm
        q = isqrt(squared.numerator//squared.denominator)
        relative = coeff / (max(abs(v[0]),abs(v[2])) + max(abs(v[1]),abs(v[2])))
        high += -(-(relative.numerator*scale)//relative.denominator)
    return F(high,scale)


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
