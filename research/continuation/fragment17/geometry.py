"""Exhaustive geometry independent of which middle positions were retained."""
from itertools import combinations
from functools import lru_cache
@lru_cache(None)
def free(t):
    for k in range(t,0,-1):
        for R in combinations(range(t),k):
            if all(x+z!=2*y for x,y,z in combinations(R,3)):
                return R
assert __debug__
total=large=short=0
for t,M in ((2,3),(3,4),(4,3),(5,3)):
    n=4*t*t*M
    R=free(t)
    W=4*t*M
    for x in range(n):
        for q in range(1,n+1):
            if x+q>=n and q!=n:continue
            counts=[0]*M
            for l,y in enumerate(range(x,n,q),1):
                high,rest=divmod(y,W)
                mid,low=divmod(rest,2*t)
                if high in R and low in R and mid<M:
                    counts[mid]+=1
                total+=1
                if n<=l*t:
                    assert q*l<=2*n
                    v=min(t,(q*l*t+n-1)//n+2)
                    u=(t+q-1)//q
                    assert v*n<=4*q*t*l and t*l<=n*v
                    assert q*u<=3*t and t*l<=2*n*u
                    assert max(counts)<=len(free(v))*len(free(u))
                    large+=1
                else:
                    if q*q<=t:
                        assert (y//W-x//W+1-2)<=int(t**0.5)
                        assert max(counts)<=(int(t**0.5)+2)*len(R)
                    else:
                        assert (t+q-1)//q<=int(t**0.5)+1
                        assert max(counts)<=(int(t**0.5)+1)*len(R)
                    short+=1
print('coordinate tests, long, short',total,large,short)
