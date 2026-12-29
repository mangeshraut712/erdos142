"""Direct slot covers versus assigning the uncut pairs, peeling and matching."""
from itertools import combinations,product
from functools import lru_cache
from fractions import Fraction as F
@lru_cache(None)
def tau(rows):
    return 0 if not rows else 1+min(tau(tuple(e for e in rows if x not in e)) for x in rows[0])
def free(A):
    return not any((x+z)%2==0 and (x+z)//2 in A for x,z in combinations(A,2))
def test(A,h):
    pins=set(); odd=[]; even=[]
    for x,z in combinations(A,2):
        for y in A:
            d=x+z-2*y
            i=int(d<0)
            if abs(d)==h:
                pins.add((y,1-i));odd.append(((x,i),(z,i)))
            if abs(d)==2*h:even.append(((x,i),(z,i),(y,1-i)))
    if not odd or not even or len(set(sum(odd,())))!=2*len(odd):return
    O=[e for e in odd if not pins.intersection(e)]
    H=[e for e in even if not pins.intersection(e)]
    for bits in product((0,1),repeat=len(A)-1):
        s=dict(zip(A,(0,)+bits))
        active=lambda e:len({s[x]^i for x,i in e})==1
        U=tuple(e for e in O if active(e))
        R=tuple(e for e in H if active(e))
        def loss(rows):
            return min(tau(tuple(e for e in rows if set(c).isdisjoint(e))) for c in product(*U))
        opt=loss(R)
        assert len(U)+opt==tau(U+R)
        for e in R:
            assert all(len(set(e)&set(u))<=1 for u in U)
        orig=len(R)
        while True:
            for a,b in U:
                if any(a in e for e in R)!=any(b in e for e in R):
                    R=tuple(e for e in R if a not in e and b not in e)
                    break
            else:break
        assert loss(R)==opt
        N=[{i for i,u in enumerate(U) if set(u)&set(e)} for e in R]
        best=F(len(R))
        for k in range(len(R)+1):
            for X in combinations(range(len(R)),k):
                W=set().union(*(N[j] for j in X))
                d=k-len(W)
                if all(len(set().union(*(N[j] for j in Y)))>=len(Y)-d
                       for l in range(len(R)+1) for Y in combinations(range(len(R)),l)):
                    assert loss(tuple(R[j] for j in X))==opt
                    best=min(best,d,sum((F(1,2**len(N[j])) for j in X),F(0)))
        assert opt<=best
        yield 1,int(orig>0),orig-len(R),int(opt>0)
for h in (5,7,9,11,13):
    counts=[0]*4
    for A in combinations(range(2*h+3),5):
        if A[0] or len({x%h for x in A})<5 or not free(set(A)):continue
        for row in test(A,h):counts=[x+y for x,y in zip(counts,row)]
    print(h,*counts)
