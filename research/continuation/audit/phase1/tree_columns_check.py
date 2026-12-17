#!/usr/bin/env python3
"""Exact rational checks for the tree column construction."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import accumulate,product
from math import isqrt,floor,ceil
from random import Random
from threshold_check import ln
from many_rows_check import add
import json

def width(h):
    return 2*(isqrt(64*h-1)+1)

def update(x,z,t):
    return x+F(2,t)*(z-x)

def balanced(x):
    # The interval construction in the proof, enumerated exactly.
    bounds=[F(0)]+list(accumulate(x))
    n=bounds[-1]
    assert n.denominator==1 and all(0<=p<=1 for p in x)
    breaks=sorted({q-floor(q) for q in bounds}|{F(1)})
    out=defaultdict(F)
    def rounded(u):
        return tuple(ceil(b-u)-ceil(a-u) for a,b in zip(bounds,bounds[1:]))
    for l,r in zip(breaks,breaks[1:]):
        b=rounded((l+r)/2)
        assert max(b)<=1 and min(b)>=0 and sum(b)==n
        out[b]+=r-l
    assert sum(out.values())==1
    assert all(sum(z[j]*q for z,q in out.items())==p for j,p in enumerate(x))
    return list(out)

def coupling():
    c=Counter()
    rng=Random(142)
    for h in range(1,10):
        t=width(h)
        assert 256*h<=t*t
        states={F(1,2):F(1)}
        for i in range(h):
            assert sum(p*(x-F(1,2))**2 for x,p in states.items())<=F(i,t*t)
            keep={x:p for x,p in states.items() if F(1,4)<=x<=F(3,4)}
            assert sum(keep.values())>=F(15,16)
            c["parent_laws"]+=1
            if i in (0,h//2,h-1):
                for x in {min(keep),max(keep)}:
                    # Two t-column populations. Match both on all off-path branches.
                    hist=[x]*(t//2)+[1-x]*(t//2)
                    a=[update(q,1,t) for q in hist]
                    b=[update(q,int(j<t//2),t) for j,q in enumerate(hist)]
                    assert sum(a)==1+t//2 and sum(b)==t//2
                    for u in hist:
                        assert F(1,4)<=u<=F(3,4)
                        for q in (u,1-u):
                            assert 1/(q*sum(keep.values()))<=8
                            c["individual_likelihoods"]+=1
                    for _ in range(h-i):
                        za,zb=rng.choice(balanced(a)),rng.choice(balanced(b))
                        assert sum(za)-sum(zb)==1
                        a=[update(q,z,t) for q,z in zip(a,za)]
                        b=[update(q,z,t) for q,z in zip(b,zb)]
                        assert sum(a)==1+t//2 and sum(b)==t//2
                        c["balanced_laws"]+=2
                        c["mask_slices"]+=1
            nxt=defaultdict(F)
            for x,p in states.items():
                for z,q in ((1,x),(0,1-x)):
                    nxt[update(x,z,t)]+=p*q
            states=nxt
    return c

def assignment_law(h):
    t=width(h)
    def subtree(k,x):
        if not k:
            return {(0,):1-x,(1,):x}
        child=defaultdict(F)
        for z,q in ((1,x),(0,1-x)):
            for b,w in subtree(k-1,update(x,z,t)).items():
                child[b]+=q*w
        return {v+w:p*q for v,p in child.items() for w,q in child.items()}
    law=subtree(h,F(1,2))
    assert sum(law.values())==1
    assert all(law[tuple(1-a for a in v)]==w for v,w in law.items())
    return law

logarithm=lru_cache(maxsize=None)(ln)
def entropy(Q):
    return tuple(-sum(p*logarithm(p)[j] for p in Q.values() if p) for j in (1,0))

def entropy_checks():
    c=Counter()
    for h in (1,2,3):
        mu=assignment_law(h)
        c["masks"]+=len(mu)
        t=width(h); b=2**h
        for n in (2,3,4,5):
            U=[F(1,n)]*n
            for shift in range(3):
                Q={(0,)*b:F(1)}
                Q=add(Q,(1,)*b,U,n)
                Q=add(Q,tuple((shift+i)%3 for i in range(b)),[F(1,3),F(2,3)],n)
                base=entropy(Q)
                assert add(Q,(1,)*b,U,n)==Q
                gains={}
                for v in mu:
                    a=entropy(add(Q,v,U,n))
                    if add(Q,v,U,n)==Q:
                        gains[v]=(F(0),F(0))
                    else:
                        gains[v]=a[0]-base[1],a[1]-base[0]
                        assert gains[v][0]>0
                    c["direction_gains"]+=1
                expect=sum(mu[v]*x[0] for v,x in gains.items())
                for h1 in range(h):
                    for i in range(0,b,2**h1):
                        v=tuple(int(i<=j<i+2**h1) for j in range(b))
                        assert expect*16*t>=gains[v][1]
                        c["subtree_gain_bounds"]+=1
    return c

def greedy():
    c=Counter()
    def overflow(s,C):
        def visit(i):
            if i>=2**s: return 0
            return max(0,1+visit(2*i)+visit(2*i+1)-C[i])
        return visit(1)
    def run(s,C,order):
        remaining=list(C); need=0; available={1}
        for i in order:
            assert i in available
            j=i
            while j and not remaining[j]: j//=2
            if j: remaining[j]-=1
            else: need+=1
            available.update((2*i,2*i+1))
        return need
    rng=Random(819)
    for s in range(1,9):
        n=2**s
        if s<=3:
            slots=product(range(3),repeat=n-1)
        else:
            slots=([rng.randrange(4) for _ in range(n-1)] for _ in range(400))
        for a in slots:
            C=[0]+list(a)
            amt=overflow(s,C)
            left=list(range(1,n))
            right=[j for j in range(n-1,0,-1)]
            right.sort(key=lambda i:i.bit_length())
            for order in (left,right):
                assert run(s,C,order)==amt
                c["requests"]+=n-1
                c["capacity_cases"]+=1
    for h in range(1,300):
        t=width(h);rho=F(1,32*t)
        # (1-rho/2)^(8/rho) <= 1/16 by (1-a)^(-1)>=1+a
        # and grouping into four powers with (1+a)^m>=1+m*a.
        m=2/rho
        assert m.denominator==1 and 1+m*rho/2==2 and 4*m==8/rho
        assert 1+8*F(1,16)<=2
        c["exponential_moment_bounds"]+=1
    return c

if __name__=="__main__":
    print(json.dumps(dict(status="passed",**(coupling()+entropy_checks()+greedy())),indent=2))
