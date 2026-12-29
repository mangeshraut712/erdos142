"""Exact rational check of signed-center savings, including composite orders."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd
def omega(n):
    ps=set()
    d=2
    while d*d<=n:
        while n%d==0:
            ps.add(d)
            n//=d
        d+=1
    return len(ps)+(n>1)
for h in (7,9,15,21,25,35,45,77,105):
    units=[u for u in range(h) if gcd(u,h)==1]
    orders=[h//gcd(x,h) for x in range(1,(h+1)//2)]
    errs={n:F(2*2**omega(n),sum(gcd(j,n)==1 for j in range(n))) for n in set(orders)}
    count=positive=0
    for t in (1,2,3):
        for X in combinations(range(1,min(13,(h+1)//2)),t):
            costs=[]
            for u in units:
                ds=[(u-2)*x%h for x in X]
                saving=min(min(a,h-a) for a in ds)
                if t==1 or u==units[-1]:
                    assert saving==sum(all((c+a)%h>c and (c-a)%h>c for a in ds) for c in range(h))
                costs.append(saving)
            lower=max(0,1-sum(errs[orders[x-1]] for x in X))**2/F(4*t)
            assert F(sum(costs),h*len(units))>=lower
            positive+=lower>0
            count+=1
    print(h,count,positive)
