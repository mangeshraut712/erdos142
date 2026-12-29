"""Compare the signed graphs with direct residual covers and adaptive switches."""
from itertools import combinations,product
def subsets(V):
    return [frozenset(c) for j in range(len(V)+1) for c in combinations(V,j)]
def test(B,h,V):
    odd=[(x,y,z) for x,z in combinations(B,2) for y in B if abs(x+z-2*y)==h]
    even=[(x,y,z) for x,z in combinations(B,2) for y in B if abs(x+z-2*y)==2*h]
    def bad(v,b):
        return any(y==v and x+z-2*y==(2*b-1)*h for x,y,z in odd)
    def residual(S,i):
        b=lambda x:i if x in S else 1-i
        return [frozenset((x,y,z)) for x,y,z in even if b(x)==b(z)!=b(y)
                and x+z-2*y==2*h*(2*b(y)-1) and not any(bad(v,b(v)) for v in (x,y,z))]
    def alpha(W,E):
        return max(len(I) for I in subsets(W) if not any(e<=I for e in E))
    def cover(E):
        return min(len(I) for I in subsets(B) if all(e&I for e in E))
    d={v:sum(v in (x,z) for x,y,z in odd) for v in V}
    actual=max(sum(d[v] for v in S)-sum(cover(residual(S,i)) for i in (0,1)) for S in subsets(V))
    graphs=[]
    checks=singles=pairs=0
    for i in (0,1):
        L=[]; E=[]
        for x,y,z in even:
            if y in V and x+z-2*y==2*h*(2*i-1):
                if not (bad(x,1-i) or bad(z,1-i) or bad(y,i)):L.append(y)
            if {x,z}<=V and x+z-2*y==2*h*(1-2*i):
                if not (bad(x,i) or bad(z,i) or bad(y,1-i)):E.append(frozenset((x,z)))
        singles+=len(L); pairs+=len(E)
        graphs.append((set(L),E))
        for S in subsets(V):
            R=residual(S,i)
            exact=min(len(P)+len(S)-alpha(S,[e&S for e in R if not e&P]) for P in subsets(set(B)-S))
            assert exact==cover(R)
            checks+=1
    lower=max(sum(d[v]-2 for v in S)+sum(alpha(S-L,E) for L,E in graphs) for S in subsets(V))
    assert 0<=lower<=actual
    return checks,singles,pairs,lower
from random import Random
rng=Random(142)
for h in (9,15,21):
    counts=[0]*4
    for _ in range(120):
        B=[]
        for v in rng.sample(range(5*h),5*h):
            if any((x-v)%h==0 for x in B):continue
            if any(x+y==2*v or v+x==2*y or v+y==2*x for x,y in combinations(B,2)):continue
            B.append(v)
            if len(B)==8:break
        for parity in (0,1):
            V={x for x in B if x%2==parity}
            counts=[x+y for x,y in zip(counts,test(B,h,V))]
    print(h,*counts)
