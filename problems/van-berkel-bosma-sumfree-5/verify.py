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

PART = 5
from collections import Counter
from fractions import Fraction
def check_condition(condition, message):
    if not condition:
        raise ValueError(message)


def eval_L(f: int, d: int) -> Fraction:
    """Evaluate Definition 3 (\\LL_f(d), main.tex lines 285-344) in exact arithmetic."""
    if f < 1 or d < 1:
        raise ValueError(f"Invalid parameters f={f}, d={d}")
    q_minus = f // 2
    q_plus = (f + 1) // 2
    check_condition(q_minus + q_plus == f, 'gap class counts do not sum to the period')

    if d <= f - 1:
        val = f
    else:
        # Lines 294-295: blocks of length 2f for every k >= 1:
        # block k covers [(2k-1)f, (2k+1)f - 1].
        k = (d + f) // (2 * f)
        check_condition(k >= 1, 'period index must be positive')
        check_condition((2 * k - 1) * f <= d <= (2 * k + 1) * f - 1, 'gap outside period interval')

        if (2 * k - 1) * f <= d <= (2 * k - 1) * f + q_minus:
            # Clause (2), line 297
            j = d - (2 * k - 1) * f
            val = k * (f + 1 + j)
        elif (f % 2 == 1) and d == (2 * k - 1) * f + q_plus:
            # Clause (3), line 298
            val = q_plus
        elif (2 * k - 1) * f + q_plus + 1 <= d <= (2 * k - 1) * f + q_plus + 1 + q_minus + 1:
            # Clause (4), line 300
            j = d - ((2 * k - 1) * f + q_plus + 1)
            val = k * (f + 1 + q_minus) + q_plus + 1 - j * (k - 1)
        elif 2 * k * f + 3 <= d <= (2 * k + 1) * f - 1:
            # Clause (5), lines 303-305
            val = (k + 1) * (f - 1) + 3
            if k == 1:
                val += 1
            if k == 2 and d == 4 * f + 3:
                val = 3 * f + 1
        else:
            raise AssertionError(f"Uncovered (f, d)=({f}, {d}) in block k={k}")

        # Lines 301-302: "with the correction that, if f <= 4 or k > 1 then k
        # is to be subtracted from \LL_f(2kf - 1);"
        if d == 2 * k * f - 1 and (f <= 4 or k > 1):
            val -= k

    out = Fraction(val)

    # Small-f modifications, lines 307-343
    if f == 1:
        if d == 3:
            out = Fraction(4)
        if d % 2 == 1 and d >= 7:
            out += Fraction(d + 7, 2)
    elif f == 2:
        if d == 2:
            out = Fraction(1)
        elif d == 6:
            out = Fraction(2)
        if d % 4 == 3:
            out += Fraction(d + 5, 4)
        if d % 4 == 0:
            out += Fraction(1)
    elif f == 3:
        if d % 6 == 5:
            out = Fraction(2)
        if d == 6:
            out = Fraction(4)
        elif d == 7:
            out = Fraction(2)
        elif d == 8:
            out = Fraction(4)
        elif d == 9:
            out = Fraction(4)
        elif d == 10:
            out = Fraction(5)
        elif d == 15:
            out = Fraction(26)
        if d % 6 == 4 and d >= 16:
            out += Fraction(d + 20, 6)
        if d % 6 == 3 and d >= 21:
            out += Fraction(4)
    elif f == 4:
        if d == 5:
            out = Fraction(2)
        elif d == 36:
            out = Fraction(5)
        if d % 8 == 4 and d >= 44:
            out += Fraction(d + 44, 8)

    return out


def eval_K_all(f: int, d: int) -> list[Fraction]:
    """Evaluate Definition 8 (\\KK_r(d, f), main.tex lines 510-703).

    Returns a list of all matching values (length 1 everywhere except f=2, r=2, h in {0,1,2}
    where main.tex line 607 prints `h >= 0` overlapping `h=0, 1, 2`).
    """
    if f < 1 or d < 1:
        raise ValueError(f"Invalid parameters f={f}, d={d}")
    r = ((d - 1) % (2 * f)) + 1
    h = (d - r) // (2 * f)
    check_condition(1 <= r <= 2 * f and h >= 0 and d == r + 2 * f * h, 'gap decomposition does not reconstruct the distance')

    if f >= 5:
        if r == 1:
            val = Fraction((2 * f + 1) * h + (2 * f + 7))
        elif r == 2:
            val = Fraction((2 * f) * h + (2 * f + 7))
        elif 3 <= r <= f - 1:
            val = Fraction((f + 1) * h + (3 * f + 1 + r))
        elif r == f:
            val = Fraction((4 * f + 1) * h + (5 * f - 3))
        elif r == f + 1:
            val = Fraction((2 * f + 3) * h + (2 * f + 7))
        elif r == f + 2:
            if d % (4 * f) == (f + 2) % (4 * f):
                val = Fraction((4 * f + 9) * h * h + (4 * f + 9) * h)
            elif d % (4 * f) == (3 * f + 2) % (4 * f):
                val = Fraction((4 * f + 9) * h * h + (4 * f + 9) * h - 1)
            else:
                raise AssertionError("Unreachable mod 4f branch")
        elif f + 3 <= r <= 2 * f - 2:
            q = (f + 1) // 2
            s = r - (f + q)
            if f % 2 == 0:
                if s == 0:
                    val = (
                        Fraction(9 * f + 14, 4) * h * h
                        + Fraction(15 * f + 42, 4) * h
                        + Fraction(3 * f + 2, 2)
                    )
                elif s > 0:
                    val = (
                        Fraction(9 * f + 16 - 2 * s, 4) * h * h
                        + Fraction(15 * f + 40 + 10 * s, 4) * h
                        + Fraction(3 * f + 2 * s, 2)
                    )
                else:
                    val = (
                        Fraction(9 * f + 16 + 2 * s, 4) * h * h
                        + Fraction(15 * f + 42 + 6 * s, 4) * h
                        + Fraction(3 * f + 2 + 2 * s, 2)
                    )
            else:
                if s == 0:
                    val = (
                        Fraction(9 * f + 15, 4) * h * h
                        + Fraction(15 * f + 45, 4) * h
                        + Fraction(3 * f - 1, 2)
                    )
                elif s > 0:
                    val = (
                        Fraction(9 * f + 15 - 2 * s, 4) * h * h
                        + Fraction(15 * f + 45 + 10 * s, 4) * h
                        + Fraction(3 * f + 1 + 2 * s, 2)
                    )
                else:
                    val = (
                        Fraction(9 * f + 15 + 2 * s, 4) * h * h
                        + Fraction(15 * f + 45 + 6 * s, 4) * h
                        + Fraction(3 * f + 3 + 2 * s, 2)
                    )
        elif r == 2 * f - 1:
            val = Fraction(f * h + (2 * f + 1))
        elif r == 2 * f:
            val = Fraction(f * h + (f + 2))
        else:
            raise AssertionError(f"Uncovered residue r={r} for f={f}")

        # Clause (k) corrections, lines 565-572
        if h == 0:
            val -= Fraction(2 * f + r)
        if h == 1:
            val -= Fraction(3 * f + r)
        if r == 1 and h == 0:
            val += Fraction(f - 5)
        if r == 1 and h == 1:
            val -= Fraction(5)
        if r == 1 and h == 2:
            val -= Fraction(4 * f + 7)
        if r == 2 and h == 0:
            val += Fraction(f - 4)
        if r == 2 and h == 1:
            val -= Fraction(3)
        if r == 3 and h == 2:
            val += Fraction(4 * f + 1)
        return [val]

    if f == 1:
        if r == 1:
            if h == 0:
                return [Fraction(2)]
            if h == 1:
                return [Fraction(4)]
            if h == 2:
                return [Fraction(5)]
            return [Fraction(h + 4)]
        return [Fraction(0) if h == 0 else Fraction(1)]

    if f == 2:
        if r == 1:
            if h == 0:
                return [Fraction(3)]
            if h == 1:
                return [Fraction(4)]
            if h == 2:
                return [Fraction(6)]
            return [Fraction(5 * h + 11)]
        if r == 2:
            out: list[Fraction] = []
            if h == 0:
                out.append(Fraction(2))
            elif h == 1:
                out.append(Fraction(5))
            elif h == 2:
                out.append(Fraction(7))
            # Line 607 literally states `5h+11, if h >= 0.`
            if h >= 0:
                out.append(Fraction(5 * h + 11))
            return out
        if r == 3:
            return [Fraction(2 * h + 5)]
        return [Fraction(2 * h + 6)]

    if f == 3:
        if r == 1:
            if h == 0:
                return [Fraction(4)]
            if h == 1:
                return [Fraction(5)]
            if h == 2:
                return [Fraction(8)]
            return [Fraction(7 * h + 13)]
        if r == 2:
            if h == 0:
                return [Fraction(4)]
            if h == 1:
                return [Fraction(5)]
            return [Fraction(6 * h + 13)]
        if r == 3:
            if h == 0:
                return [Fraction(4)]
            if h == 1:
                return [Fraction(19)]
            if h == 2:
                return [Fraction(36)]
            if h == 3:
                return [Fraction(81)]
            return [Fraction(10 * h + 19)]
        if r == 4:
            return [Fraction(4) if h == 0 else Fraction(9 * h + 14)]
        if r == 5:
            if h == 0:
                return [Fraction(9)]
            if h == 1:
                return [Fraction(26)]
            return [Fraction(21, 2) * h * h + Fraction(27, 2) * h]
        return [Fraction(3 * h + 5)]

    # f == 4
    if r == 1:
        if h == 0:
            return [Fraction(5)]
        if h == 1:
            return [Fraction(6)]
        if h == 2:
            return [Fraction(10)]
        return [Fraction(9 * h + 15)]
    if r == 2:
        if h == 0:
            return [Fraction(5)]
        if h == 1:
            return [Fraction(6)]
        return [Fraction(8 * h + 15)]
    if r == 3:
        if h == 0:
            return [Fraction(5)]
        if h == 1:
            return [Fraction(6)]
        if h == 2:
            return [Fraction(43)]
        return [Fraction(5 * h + 16)]
    if r == 4:
        if h == 0:
            return [Fraction(5)]
        if h == 1:
            return [Fraction(12)]
        if h == 2:
            return [Fraction(116)]
        if h == 3:
            return [Fraction(112)]
        if h == 4:
            return [Fraction(193)]
        return [Fraction(32 * h + 40)]
    if r == 5:
        if h == 0:
            return [Fraction(5)]
        if h == 1:
            return [Fraction(13)]
        return [Fraction(11 * h + 15)]
    if r == 6:
        if h == 0:
            return [Fraction(5)]
        if h == 1:
            return [Fraction(14)]
        if h == 2:
            return [Fraction(20)]
        if h == 3:
            return [Fraction(51)]
        if h % 2 == 0:
            return [Fraction(25, 4) * h * h - Fraction(7)]
        return [Fraction(25, 4) * h * h - Fraction(29, 4)]
    if r == 7:
        return [Fraction(11) if h == 0 else Fraction(4 * h + 9)]
    return [Fraction(4 * h + 6)]


# ---------------------------------------------------------------------------
# 2. Independent Greedy 2-Sumfree Sequence Generators (Two Separate Engines)
# ---------------------------------------------------------------------------

class Invalid(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise Invalid(message)


def term(w, i):
    head, block = w['preperiod_terms'], w['period_terms']
    if i < len(head):
        return head[i]
    q, j = divmod(i-len(head), len(block))
    return q*w['m']+block[j]


def words(w):
    head, block = w['preperiod_terms'], w['period_terms']
    k,p,m = w['k'], w['p'], w['m']
    require(len(head)==k and len(block)==p and p>0 and m>0,'word lengths')
    require(w['f']>0 and w['d']>0 and w['g']==w['f']+w['d'],'parameters')
    require([term(w,i) for i in range(2)]==[w['f'],w['g']],'initial terms')
    gaps = [term(w,i+1)-term(w,i) for i in range(k+p)]
    require(all(x>0 for x in gaps),'positive gaps')
    require(gaps[:k]==w['preperiod_differences'] and gaps[k:]==w['period_differences'],'gap annotation')
    require(sum(gaps[k:])==m,'period displacement')
    for q in range(1,p):
        if p%q==0:
            require(gaps[k:]!=gaps[k:k+q]*(p//q),'imprimitive word')
    if k:
        require(gaps[k-1]!=gaps[-1],'extendible preperiod')
    # Any eventual period of a primitive infinite word is a multiple of p;
    # all such shifts see the same preceding periodic letter.


def member(w,n):
    return n in w['preperiod_terms'] or any(
        n>=b and (n-b)%w['m']==0 for b in w['period_terms'])


def finite(w):
    M, stop = w['M'], w['cutoff']
    require(M>w['g'] and stop==5*M,'cutoff')
    # At M+1 the proposed set must already repeat modulo M.
    require(M%w['m']==0 and M+1>=w['period_terms'][0],'alignment')
    selected=[w['f'],w['g']]
    excluded={sum(selected)}
    for n in range(w['g']+1,stop+1):
        if n not in excluded:
            excluded.update(n+s for s in selected)
            selected.append(n)
    values=set(selected)
    raw=[n in values for n in range(1,stop+1)]
    blocks=[raw[j*M:(j+1)*M] for j in range(5)]
    require(any(blocks[1]) and blocks[1:]==[blocks[1]]*4,'five-block theorem')
    require(all(bit==member(w,n) for n,bit in enumerate(raw,1)),'greedy prefix')
    return sum(blocks[1])


def multiply(a,b):
    out=Counter()
    for i,ai in a.items():
        for j,bj in b.items():
            out[i+j]+=ai*bj
    return out


def rational(w):
    # A=N/(1-z^m), with N=(1-z^m)P+B for the two finite words P,B.
    m=w['m']
    numer=Counter(w['period_terms'])
    for v in w['preperiod_terms']:
        numer[v]+=1
        numer[v+m]-=1
    # H/(1-z^(2m))^2 = A(z)^2 - A(z^2). Keep signed coefficients.
    T=2*m
    H=multiply(multiply(numer,numer),{0:1,m:2,T:1})
    for v,c in numer.items():
        H[2*v]-=c
        H[2*v+T]+=c
    base=max(max(H)+1,w['g']+1,w['period_terms'][-1]+1)
    coeff=[]
    for n in range(base+2*T):
        c=H[n]+(2*coeff[n-T] if n>=T else 0)-(coeff[n-2*T] if n>=2*T else 0)
        require(c>=0 and c%2==0,'unordered pair count')
        if n>w['g']:
            require((c==0)==member(w,n),'series greedy rule')
        coeff.append(c)
    # For n>=base the homogeneous second finite difference at lag T is 0.
    # Each residue is affine forever; nonmembers must stay positive and
    # members must stay at zero. Membership is already cyclic here.
    for n in range(base,base+T):
        slope=coeff[n+T]-coeff[n]
        require(slope>=0 and (not member(w,n) or slope==0),'series tail')
    return base,T



def evaluate(w):
    values = [w[key] for key in ("f","g","d","k","p","m","formula_value","M","cutoff")]
    require(all(type(value) is int and abs(value) <= 30_000 for value in values),
            "integer certificate parameters")
    for key in ("preperiod_terms","period_terms","preperiod_differences","period_differences"):
        require(type(w[key]) is list and len(w[key]) <= 500 and
                all(type(x) is int and 0 < x <= 10_000 for x in w[key]), "invalid word data")
    require(w["m"] <= 5000 and w["cutoff"] <= 30_000, "proof cutoff too large")
    words(w)
    finite(w)
    rational(w)
    if PART == 5:
        result = [eval_L(w["f"],w["d"])]
        actual = w["p"]
    else:
        result = eval_K_all(w["f"],w["d"])
        actual = w["k"]
    require(len(set(result)) == 1 and result[0] == w["formula_value"] != actual,
            "does not contradict the unambiguous printed formula")
    return w["f"] + w["g"]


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
