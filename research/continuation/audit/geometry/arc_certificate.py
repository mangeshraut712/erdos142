"""Independent integer checker for retained arc certificates.

This program has no third-party dependencies. The finite hypotheses
consist solely of the integer filter rows, their thresholds and the
tested widths. The search used to find them is not a dependency.
"""
from fractions import Fraction as F
from pathlib import Path
from math import comb,gcd
from functools import lru_cache
from itertools import accumulate
import sys,hashlib
assert __debug__

def read_filters(path):
    it=iter(map(int,path.read_text().split()))
    for case in range(1,next(it)+1):
        D,n,a,b,nr=(next(it) for _ in range(5))
        assert 1<=D<n-2 and 0<a<b and nr>0
        rows=[]
        for j in range(nr):
            length=next(it)
            assert 1<length<=n-D-1
            c=tuple(next(it) for _ in range(length))
            assert c[0]*c[-1]!=0
            rows.append(c)
        yield case,D,n,F(a,b),rows
    assert next(it,None) is None

def derivative_filter(c,D):
    H=list(c)
    for _ in range(D+1):
        H=[a-b for a,b in zip([0]+H,H+[0])]
    assert sum(H)==0
    return sum(x for x in H if x>0)

def word_list(D,n,w,rows):
    bound=(w.numerator*(1<<D)-1)//w.denominator
    out={(i,) for i in range(-bound,bound+1)}
    filtered={len(c):[] for c in rows}
    for c in rows:
        M=derivative_filter(c,D)
        assert M>0
        filtered[len(c)].append((c,(w.numerator*M-1)//w.denominator))
    counts=[len(out)]
    for length in range(2,n-D):
        rem=set()
        for V in out:
            for i in range(-bound,bound+1):
                U=V+(i,)
                if U[1:] not in out:continue
                if all(abs(sum(x*y for x,y in zip(U,c)))<=cut
                                    for c,cut in filtered.get(length,())):
                    rem.add(U)
        counts.append(len(rem))
        out=rem
    return out,counts

def core(T):
    h=0
    while True:
        X={u[:-1] for u in T}
        Y={u[1:] for u in T}
        U={u for u in T if u[:-1] in Y and u[1:] in X}
        if len(U)==len(T):break
        T=U
        h+=1
    assert len(T)==len(X)==len(Y) and X==Y
    return h,T

def cycles(T):
    foll={u[:-1]:u[1:] for u in T}
    while foll:
        v0=v=min(foll)
        block=[]
        while True:
            block.append(v[0])
            v=foll.pop(v)
            if v==v0:break
        assert sum(block)==0
        yield tuple(block)

def centered_integral(v):
    assert sum(v)==0
    t=tuple(accumulate((0,)+tuple(v[:-1])))
    m=F(sum(t),len(t))
    return tuple(x-m for x in t)
def solve(P,D):
    t=P
    for i in range(D+1):t=centered_integral(t)
    assert sum(t)==0
    v=t
    for i in range(D+1):v=tuple(b-a for a,b in zip(v,v[1:]+v[:1]))
    assert v==P
    return t
def divrem(a,b):
    assert b[-1]==1
    a=list(a)
    z=[0]*max(0,len(a)-len(b)+1)
    while len(a)>=len(b):
        d=len(a)-len(b);z[d]=a[-1]
        for j,y in enumerate(b):a[d+j]-=z[d]*y
        assert a.pop()==0
    return tuple(z),tuple(a)
@lru_cache(None)
def phi(q):
    z=(-1,)+(0,)*(q-1)+(1,)
    for r in range(1,q):
        if q%r==0:
            z,b=divrem(z,phi(r));assert not any(b)
    assert len(z)-1==sum(gcd(i,q)==1 for i in range(q))
    return z

def spectrum(t):
    # The Fourier frequencies of primitive order j are all absent iff
    # the associated cyclotomic polynomial divides the time polynomial.
    q=len(t)
    return {j for j in range(2,q+1) if q%j==0 and any(divrem(t,phi(j))[1])}

def evaluate(cases,widths):
    for (idx,D,n,w,rows),trial in zip(cases,widths,strict=True):
        words,cnt=word_list(D,n,w,rows)
        h,T=core(words)
        vals=list(cycles(T))
        vals=sorted(vals)
        R=[solve(t,D) for t in vals]
        assert all(len(t)==len(u) for t,u in zip(vals,R))
        A=[spectrum(t) for t in R]
        B=[spectrum(tuple(z*z for z in t)) for t in R]
        print('CASE',idx,D,n,w.numerator,w.denominator,len(rows),len(words),h,len(T),len(vals))
        print('WORDS',*cnt)
        for v,r,a,b in zip(vals,R,A,B):
            gap=max(r)-min(r)
            print('CYCLE',len(v),*v,gap.numerator,gap.denominator,
                  sum(1<<x for x in a),sum(1<<x for x in b))
        for c in trial:
            assert c<=w
            keep=set();extra=set();kill=0
            for t,a,b in zip(R,A,B):
                if max(t)-min(t)>=c:kill=max(kill,len(t))
                else:
                    keep.update(a);extra.update(b)
            extra.difference_update(keep)
            deg=2*D+1+(D+1)*sum(len(phi(p))-1 for p in keep)
            deg+=sum(len(phi(p))-1 for p in extra)
            sites=max(n,deg,kill*((D+2)//2))+2*h
            print('WIDTH',c.numerator,c.denominator,sum(1<<x for x in keep),
                  sum(1<<x for x in extra),kill,deg,sites)

def tests(path):
    return [[F(s) for s in row.split()] for row in path.read_text().splitlines()]

if __name__=='__main__':
    local=Path(__file__).resolve().parent
    cases=read_filters(local/'arc_filters.txt')
    widths=tests(local/'arc_widths.txt')
    evaluate(cases,widths)
