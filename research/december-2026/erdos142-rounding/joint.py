"""Exact cyclic cancellation, sharp residue law, and finite drift expansion."""
from fractions import Fraction as F
from math import gcd,prod
from itertools import product
def f(x):
    return 1-4*min(x%1,(-x)%1)
for m,P in [(3,[3]),(9,[3]),(15,[3,5]),(27,[3]),(45,[3,5]),(105,[3,5,7])]:
    Z=prod(F(p+1,p) for p in P)
    W=[prod(F(p-1,p) for p in P if r%p==0) for r in range(m)]
    assert sum(W)==m*prod(1-F(1,p*p) for p in P)
    W=[v/sum(W) for v in W]
    V=[f(F(i,m)) for i in range(m)]
    for d in range(m):
        assert sum(W[r]*V[r*d%m] for r in range(m))==(d==0)
    # Distribution with mass 1/(mZ) at zero and all other tests tight.
    law=[F(0)]*m
    divisors=[(prod(p**a for p,a in zip(P,e)),(-1)**sum(e)) for e in product(range(2),repeat=len(P))]
    for b,sign in divisors:
        for r in range(m):law[b*r%m]+=F(sign,m*b*b)
    law=[x/sum(law) for x in law]
    assert law==W and min(law)>=0 and law[0]==1/(m*Z)
    for r in range(m):assert sum(law[d]*V[r*d%m] for d in range(m))==(r==0)
    # Compare the coefficient at scale b in the expansion before taking limits.
    cases=0
    for b in [1,P[0],P[0]**2,prod(P),P[0]*prod(P)]:
        for d in range(m):
            x=F(2*d+1,37)
            row=[f(F(r*d,m)+b*x) for r in range(m)]
            left=sum(row[r] for r in range(m) if gcd(r,b)==1)
            right=sum(F(sign,a)*sum(row[a*r%m] for r in range(m)) for a,sign in divisors if b%a==0)
            assert left==right
            cases+=1
    for d in range(m):
        for x in [F(1,2*m),F(1,5*m),F(0)]:
            lhs=sum(W[r]*(f(F(r*d,m)+x)+f(F(r*d,m)-x))/2 for r in range(1,m))
            factor=sum(W[r] for r in range(1,m) if r*d%m==0)
            assert lhs==(d==0)-W[0]-4*x*factor
            assert factor==W[0]*(gcd(d,m)*prod(1+F(1,p) for p in P if gcd(d,m)%p==0 and (m//gcd(d,m))%p!=0)-1)
    print(m,Z,law[0],cases,3*m)
