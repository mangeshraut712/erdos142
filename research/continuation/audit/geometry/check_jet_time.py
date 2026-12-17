"""Deterministic local checks of jet_random_time.tex. Standard library only."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb,prod
from random import Random
import json

rng=Random(14220261214)
checks=Counter()
P=[p for p in range(2,499) if all(p%d for d in range(2,p))]

def rank(A,p):
    A=[[x%p for x in r] for r in A]
    h=len(A); s=0
    for c in range(len(A[0])):
        if s>=h: break
        k=next((i for i in range(s,h) if A[i][c]),None)
        if k is None: continue
        A[s],A[k]=A[k],A[s]
        inv=pow(A[s][c],-1,p)
        A[s]=[x*inv%p for x in A[s]]
        for i in range(s+1,h):
            A[i]=[(x-y*A[i][c])%p for x,y in zip(A[i],A[s])]
        s+=1
    return s

def probe(p,a):
    q=p
    while q*p<=a: q*=p
    assert q*q>a
    return q

def digits():
    for a in [2,3,5,7,16,23,31,32,33,41,49,72,81]:
        for p in P[:16]:
            q=probe(p,a)
            rows=[tuple(comb(t,j)%p for j in range(a)) for t in range(166)]
            bits=[]
            i=1
            while i<q: bits.append(i); i*=p
            for t in range(166):
                assert all(rows[t][i]==(t//i)%p for i in bits)
                checks['Lucas digit identities']+=len(bits)
            for d in range(1,166):
                family=[probe(b,a) for b in P if b<=d and d%probe(b,a)==0]
                assert d%prod(family)==0 and a**len(family)<=d*d
                checks['coprime product estimates']+=1
                if d%q:
                    assert rows[d] != rows[0]
                    s=rng.randrange(166-d)
                    assert rows[d+s]!=rows[s]
                    checks['probe separations']+=2
    for p in P[25:40]:
        for _ in range(20):
            T=rng.sample(range(97),10)
            B=[[comb(t,j) for j in range(10)] for t in T]
            assert rank(B,p)==10
            W=[[a-b for a,b in zip(B[2*i],B[2*i+1])] for i in range(5)]
            assert rank(W,p)==5
            checks['ten-point and five-pair ranks']+=1

def cube():
    # Directly average small coefficient grids, comparing every pair
    # to the digit-based bound, including a grid not divisible by p.
    for p,a,v in ((2,4,5),(3,4,5),(5,3,8),(7,3,9),(11,3,10)):
        q=probe(p,a)
        T=[3*i for i in range(18)]
        n=len(T)
        rows=[[comb(t,j)%p for j in range(a)] for t in T]
        counts=Counter()
        dense=F(0)
        for x in product(range(v),repeat=a):
            y=[(19*t+sum(u*w for u,w in zip(r,x)))%p for r,t in zip(rows,T)]
            s=len(set(y))
            if 10*s<=n: dense+=F(1,s)
            for i,j in combinations(range(n),2):
                if y[i]==y[j]: counts[i,j]+=1
            checks['coefficient vectors']+=1
        total=0
        for i,j in combinations(range(n),2):
            event=F(counts[i,j],v**a)
            if (T[i]-T[j])%q:
                assert event<=F(1,p)+F(1,v)
            total+=2*counts[i,j]
            checks['pair probability tests']+=1
        assert dense*9*n*n<=10*total
        checks['inverse residue expectations']+=1

def profiles():
    for k,a in [(16,6),(39,11),(121,35)]:
        v=k**(3*a); H=k**(5*a); K=H*k*k; U=K*k**4
        for _ in range(8):
            c=[rng.randrange(v) for _ in range(a)]
            y=[H*t+sum(w*comb(t,j) for j,w in enumerate(c)) for t in range(k)]
            for t,yt in enumerate(y):
                assert H*t<=yt and 4*yt<4*H*t+H and yt<K
                checks['time profile sites']+=1
            for x,z in combinations(y,2):
                assert 2*(z-x)>=H and U<=2*k**6*(z-x)
                checks['scaled separations']+=1
    assert 1043000-1000600>40000
    assert 1043000+501002+128<39996*128
    assert 1000500-128>1000200
    checks['lift exponent margins']=3

digits(); cube(); profiles()
print(json.dumps(checks,indent=2,sort_keys=True))
