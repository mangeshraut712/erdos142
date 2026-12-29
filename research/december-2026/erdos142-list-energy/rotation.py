"""Exact integer phases for the simultaneous uniqueness test."""
from itertools import combinations
from collections import defaultdict
from math import gcd
def inspect(k,A,P,r,B,H):
    def norm(x):
        a=x*r%P
        return min(a,P-a)
    assert all(norm(2*d*(x-y))>8*k*B for x,y in combinations(A,2) for d in range(1,k))
    slots={}
    heights=defaultdict(set)
    rows=0
    for h in range(1,H+1,2):
        if norm(h)>B:continue
        T={2*x+i*h:x for x in A for i in (0,1)}
        for a,b in combinations(sorted(T),2):
            if (b-a)%2==0:continue
            vals=[a+i*(b-a) for i in range(k)]
            if any(x not in T for x in vals):continue
            W=tuple(T[x] for x in vals)
            assert len(set(W))==k
            rows+=1
            for i,j in combinations(range(k),2):
                key=(W[i],W[j],i,j)
                assert slots.setdefault(key,(h,W))==(h,W)
                heights[tuple(sorted((W[i],W[j])))].add(h)
    assert all(len(L)<=k for L in heights.values())
    return rows,len(slots),len(heights)
for k in range(3,8):
    q=1009
    A=list(range(12))
    P=10**9+7
    r=round(P/q)
    B=12000
    # Alternating increments give a witness at height q.
    Y=[x+q*(x//2) for x in A]
    print(k,*inspect(k,Y,P,r,B,7*q))
from fractions import Fraction as F
count=0
for a,b in combinations(range(1,32,2),2):
    for eta in (F(1,7),F(1,33)):
        def intervals(t):
            return [(max(0,(j-eta)/t),min(1,(j+eta)/t)) for j in range(t+1)]
        V=intervals(b)
        joint=sum(max(0,min(y,w)-max(x,z)) for x,y in intervals(a) for z,w in V)
        assert abs(joint-4*eta**2)<=4*eta*gcd(a,b)/b
        count+=1
print('covariance bounds',count)
