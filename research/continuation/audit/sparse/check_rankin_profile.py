"""Exact finite tests for norm selection, Fourier averaging and suffix truncation."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt
from random import Random
import json

def prime(n):
    return next(m for m in range(n,2*n+1) if all(m%u for u in range(2,isqrt(m)+1)))

def free(G,k):
    for x,y,z in product(G,repeat=3):
        if x==y==z:
            continue
        if all(x+i*(y-x)+i*(i-1)//2*(x+z-2*y) in G for i in range(3,k)):
            return False
    return True

def mask(q,d,k,out):
    p=prime(10*d*q*q+1)
    G=set()
    for x in range(min(40,p//16)):
        if free(G|{x},k):
            G.add(x)
    assert free(G,k)
    b=2*q-1
    X={sum(z*b**i for i,z in enumerate(u)):sum(z*z for z in u) for u in product(range(q),repeat=d)}
    rng=Random(142+q+d+k)
    for a in rng.sample(range(1,p),6):
        count=Counter((g-a*w)%p for w in X.values() for g in G)
        assert sum(count.values())==len(G)*q**d
        for t in rng.sample(sorted(count),min(len(count),8)):
            C={c for c,w in X.items() if (a*w+t)%p in G}
            assert len(C)==count[t]
            for x,y in product(C,repeat=2):
                assert x==y or any(x+i*(y-x) not in C for i in range(2,k))
                out['digit_progression_pairs']+=1
            out['masked_sets']+=1
    # In the average over a, every nonzero phase multiplier is permuted.
    for c in range(1,min(11,p)):
        assert {2*c*a%p for a in range(1,p)}==set(range(1,p))
        out['nonzero_phase_permutations']+=1
    # Exact Fourier expansion in the ring Z[z]/(1+z+...+z^(p-1)).
    for h in rng.sample(range(p),min(p,12)):
        E=Counter((h-u)*j%p for j in range(p) for u in G)
        assert E[0]-p*(h in G)==len(G)-(h in G)
        assert all(E[r]==len(G)-(h in G) for r in range(1,p))
        out['cyclotomic_expansions']+=1
    E=Counter((u-v)*j%p for j in range(p) for u,v in product(G,repeat=2))
    assert E[0]-p*len(G)==len(G)*(len(G)-1)
    assert all(E[r]==len(G)*(len(G)-1) for r in range(1,p))
    out['cyclotomic_parseval']+=1

def gram(out):
    for d in [4,5,6]:
        n=2**d
        rng=Random(142+d)
        chi=[[(-1)**((x&j).bit_count()) for j in range(n)] for x in range(n)]
        for _ in range(35):
            w=[rng.randrange(12) for x in range(n)]
            m=sum(w)
            f=[rng.randrange(-wx,wx+1) for wx in w]
            alpha=sum(abs(v) for v in f)
            assert alpha>0
            a=[sum(chi[x][j]*f[x] for x in range(n)) for j in range(n)]
            b=[sum(chi[x][j]*w[x] for x in range(n)) for j in range(n)]
            L=max(w)*n
            E=[j for j in range(n) if a[j]**2*L>=alpha**2*m]
            rest=[j for j in range(n) if j not in E]
            assert sum(v*v for v in a)<=L*alpha
            assert len(E)*alpha*m<=L*L
            assert sum(a[j]**4 for j in rest)<=m*alpha**3
            # Gram compression and an exact Gershgorin operator bound.
            R=max([sum(abs(b[i^j]) for j in E) for i in E] or [0])
            assert sum(a[j]**2 for j in E)<=R*alpha
            assert sum(v**4 for v in a)<=(R+m)*alpha**3
            assert sum(v**4 for v in a)<=L*alpha**3
            out['compressed_fourth_bounds']+=1

def reserve(out):
    for r in range(12,512):
        assert F(12,r)<=1 and F(12,r)*F(2*r,3)==8
        assert F(12,r)*F(r,24)==F(1,2)
        assert F(r,96)*2+F(r,48)<=F(r,24)<F(r,3)
        out['compression_exponents']+=1
    for s in range(3,10):
        for d in [404,405,409,510,910,4096,65537]:
            h=d**(s-1)
            for t in [0,1,9,h//2,h,d*h//400-1]:
                r=100+(100*t+h-1)//h
                assert 12<=r<=d//2
                assert r*h>=48*(t+2*h)
                assert (t//h)**s<=t
                assert (r-101)**s<=100**s*(1+t)
                out['rare_suffix_budgets']+=1
    rng=Random(143)
    for _ in range(60):
        M=9
        m=[rng.randrange(M+1) for _ in range(400)]
        z=sum(m)
        for i in range(1,M+1):
            fail=sum(t for t in m if t<i)
            assert F(fail,z)<=F(len(m)*M,z)*F(i,M)
            out['conditional_rare_bounds']+=1

if __name__=='__main__':
    out=Counter()
    for q,d,k in [(2,5,5),(3,5,5),(4,4,6),(5,4,8),(8,3,9)]:
        mask(q,d,k,out)
    gram(out)
    reserve(out)
    print(json.dumps(dict(out),sort_keys=True,indent=2))
