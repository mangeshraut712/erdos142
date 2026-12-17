"""Check frame, leverage, deletion and p-adic projection estimates independently.
Standard library only. No sample certificate proves the asymptotic inequalities.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import gcd,prod,comb
import json

counts=Counter()
def primitive(a):
    d=gcd(*a)
    assert d
    return [x//d for x in a]

def leverages(S,k=None):
    """Integer orthogonal polynomials constructed by a three-term recurrence."""
    S=tuple(S)
    k=len(S) if k is None else k
    l=[F(0)]*len(S)
    vs=[]
    for j in range(k):
        a=[x*y for x,y in zip(S,vs[-1])] if j else [1]*len(S)
        for v in vs[-2:]:
            numer=sum(x*y for x,y in zip(a,v))
            denom=sum(x*x for x in v)
            a=primitive([x*denom-y*numer for x,y in zip(a,v)])
        assert all(sum(x*y for x,y in zip(a,v))==0 for v in vs)
        vs.append(a)
        n=sum(x*x for x in a)
        l=[z+F(x*x,n) for z,x in zip(l,a)]
        assert sum(l)==j+1
        if S==tuple(range(len(S))):
            m=len(S)
            for i,x in enumerate(a):
                f=(i+1)*(m-1-i)*(x-a[(i+1)%m])+i*(m-i)*(x-a[i-1])
                assert f==j*(j+1)*x
                assert (i+1)*(m-i)*l[i]**2 <= (18*(j+1))**2
                counts['eigen_and_point']+=1
        yield dict(zip(S,l))

def delta(T):
    return prod(b-a for a,b in combinations(T,2))

def check_sample(S,l):
    m=max(S)+1
    h=int(sum(l.values()))
    w={T:delta(T)**2 for T in combinations(S,h)}
    total=sum(w.values())
    good={T:k for T,k in w.items() if k*max(3,m)**(2*h)>=max(w.values())}
    assert sum(good.values())*2 >= total
    for t in S:
        a=F(sum(k for T,k in w.items() if t in T),total)
        assert a==l[t]
        assert F(sum(k for T,k in good.items() if t in T),sum(good.values()))<=2*a
        counts['sampling_marginals']+=1

for n in range(1,10):
    I=tuple(range(n))
    base=list(leverages(I))
    for k in range(1,n+1):
        for S in combinations(I,k):
            for j,l in enumerate(leverages(S)):
                check_sample(S,l)
                assert all(l[x]>=base[j][x] for x in S)
                assert sum(l[x]-base[j][x] for x in S)==sum(base[j][x] for x in I if x not in l)
                counts['restricted_frames']+=1
for n,h in ((90,60),(411,36),(1000,16)):
    for l in leverages(range(n),h):
        pass

def val(x,p):
    assert x
    e=0
    while x%p==0:
        e+=1
        x//=p
    return e

def costs(T,p,L):
    """All derivative costs, not just those realized on one polynomial.
    Parametrize solutions mod p^B by homogeneous Z/(p^B) columns.
    The first integral jet constraints are imposed one at a time.
    """
    k=max(T)+1
    m=len(T)
    collisions=sum(2*val(y-x,p) for x,y in combinations(T,2))
    E=F(collisions,m*m)
    B=1+int(16*L*E)
    mod=p**B
    basis=[[int(i==j) for i in range(L)] for j in range(L)]
    def probe(raw):
        a=[sum(u*v for u,v in zip(raw,row))%mod for row in basis]
        e,i=min((val(x,p) if x else B,i) for i,x in enumerate(a))
        return a,i,B-e
    def impose(raw):
        a,i,b=probe(raw)
        if not b:
            return
        norm=p**(B-b)
        q=p**b
        iv=pow(a[i]//norm,-1,q)
        pivot=basis[i]
        for j in range(L):
            if j!=i and a[j]:
                alpha=(a[j]//norm*iv)%q
                basis[j]=[(z-alpha*x)%mod for z,x in zip(basis[j],pivot)]
        basis[i]=[(x*q)%mod for x in pivot]
        assert probe(raw)[2]==0
    H=1
    while p**H<=k:
        H+=1
    ilog=0
    while p**(ilog+1)<=L:
        ilog+=1
    s=len(set(t%p for t in T))
    for j in range(L):
        rows=[[0]*j+[comb(v,j)*t**(v-j) for v in range(j,L)] for t in T]
        if j*m>=10*L:
            b=[probe(r)[2] for r in rows]
            assert max(b)<=16*L*E
            if max(b):
                assert j*s < L
                counts['nonzero_jets']+=1
            counts['denominators']+=len(b)
            for d in range(1,j+1):
                # The random-sum reduction costs the sharper factor p/(p-1).
                assert d*(p-1)*sum(z>H*d+ilog for z in b)<=p*L
                counts['valuation_tails']+=1
        for r in rows:
            impose(r)
for p in (2,3,5,11,37):
    for L in (5,9,16):
        for T in [tuple(i*p for i in range(32)),tuple(i*p*p for i in range(30)),
                  tuple(i*p+int(i%5==0) for i in range(37)),
                  tuple(sorted(set([p**3*i for i in range(20)]+[p**3*i+1 for i in range(18)])))]:
            costs(T,p,L)

print(json.dumps(dict(counts),sort_keys=True,indent=2))
