from itertools import combinations,product
from collections import Counter
c=Counter()
def free(A):return not any(2*y-x in A for x,y in combinations(sorted(A),2))
def subs(A):return (set(t) for j in range(len(A)+1) for t in combinations(sorted(A),j))
def rank(n):
    return next(j for j in range(n,-1,-1) if any(free(t) for t in combinations(range(n),j)))
R=[rank(n) for n in range(19)]
for n in range(3,10):
    for A in subs(range(n)):
        if not free(A):continue
        for h in range(1,n+1,2):
            D={frozenset((x,y,z)) for x,y,z in product(A,repeat=3) if abs(x+z-2*y)==h}
            Dlong={frozenset((x,y,z)) for x,y,z in product(A,repeat=3) if abs(x+z-2*y)==h and z-x>h}
            rev=set()
            I=[set(range(b-h,b)) for b in range(h,n+1)]
            for b in range(h,n+1):
                T={x+h:x for x in A if x+h<b}|{x:x for x in A if x>=b}
                assert len(T)==len(A)-len(A&set(range(b-h,b)))
                rev.update(frozenset((T[x],T[y],T[2*y-x])) for x,y in combinations(sorted(T),2) if 2*y-x in T)
            assert rev==Dlong
            local={frozenset((x,y,z)) for i in I for x,y,z in product(i&A,repeat=3) if x!=z and (x+z-2*y)%h==0}
            pairs={frozenset((x,x+h)) for x in A if x+h in A}
            assert D==rev|local|pairs
            for P in subs(A):
                if not all(P&s for s in D):continue
                E=A-P
                w=[len(E&i) for i in I]
                assert len(E)-min(w)<=R[n-h] and len(E)+max(w)<=R[n+h]
                assert max(w)-min(w)<=R[n-h]+R[n+h]-2*len(E)
                assert sum(abs(a-b) for a,b in zip(w,w[1:]))==sum(x<n-h for x in E)+sum(x>=h for x in E)
                c['covers']+=1
            c['cases']+=1
print(c)

# DG
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from runpy import run_path
opt=run_path(str(Path(__file__).resolve().parents[1]/'erdos142-odd-cut/check.py'))['opt']
@lru_cache(None)
def laws(W):
    if not W:return {():F(1)}
    V=set().union(*W)
    out=Counter()
    for x in V:
        group=frozenset(w for w in W if x in w)
        for rest,p in laws(W-group).items():
            out[(group,)+rest]+=p/len(V)
    return out
@lru_cache(None)
def scores(W):
    if not W:return F(0),0
    D=[scores(frozenset(w for w in W if x not in w)) for x in set().union(*W)]
    return 1+sum(a for a,b in D)/len(D),1+min(D)[1]
def compare(W,C,a):
    rows=[frozenset(w for j,w in W if j==h) for h in {i for i,w in W}]
    P=list(subs([p for p in C if C[p]>1]))
    def residual(S,T):return frozenset(w for w in S if not any(set(p)<=w for p in T))
    best=min(len(T)+sum(scores(residual(S,T))[0] for S in rows) for T in P)
    c['exact']+=int(best)==a
    greedy=min(len(T)+sum(scores(residual(S,T))[1] for S in rows) for T in P)
    val=0
    for O in product(*(laws(S).items() for S in rows)):
        weight=F(1)
        for L,p in O:weight*=p
        val+=weight*min(len(T)+sum(bool(residual(G,T)) for L,p in O for G in L) for T in P)
    assert a<=val<=best and a<=greedy<=best
    c['adaptive']+=int(val)==a
    c['greedy']+=greedy==a
    c['improved']+=val<best


def rows(A,h,n):
    Y={2*x+j*h:x for x in A for j in (0,1) if 2*x+j*h<2*n}
    return frozenset(frozenset((Y[x],Y[y],Y[2*y-x])) for x,y in combinations(sorted(Y),2) if 2*y-x in Y)
c=Counter()
for n in range(6,17):
    for A in combinations(range(n),R[n]):
        if not free(A):continue
        for q in range(3,2*n,2):
            if len({x%q for x in A})!=len(A):continue
            W=frozenset((h,w) for h in range(q,2*n,2*q) for w in rows(A,h,n))
            if W:compare(W,Counter(p for h,w in W for p in combinations(sorted(w),2)),opt(W))
print(c)

A={0,1,3,9,12,13,19,20,22}
assert free(A) and not any(free(set(t)) for t in combinations(range(23),10))
assert len({x%15 for x in A})==9
W=rows(A,15,23)
print(sorted(sorted(w) for w in W),scores(W))
for x in sorted(A):print(x,*scores(frozenset(w for w in W if x not in w)))
