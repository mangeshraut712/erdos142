from fractions import Fraction as F
from collections import Counter
from functools import lru_cache
from itertools import combinations
C=Counter()
# x=1/v. Only minimum edge counts at each size can attain a positive-price maximum.
@lru_cache(None)
def lines(k,n):
    edges=[(sum(1<<(a+i*d) for i in range(k)),d) for d in range(1,n) for a in range(n-(k-1)*d)]
    best={}
    for A in range(1<<n):
        m=A.bit_count()
        steps=[d for f,d in edges if f&A==f]
        e=len(steps)
        if m not in best or best[m][0]>e: best[m]=(e,[])
        if e==best[m][0]:best[m][1].append(steps)
    return [(m,e,S) for m,(e,S) in best.items()]
def val(k,n,x):
    return max(m-e*x for m,e,S in lines(k,n))
@lru_cache(None)
def cuts(k,n):
    out=set()
    for (m,e,_),(j,f,_) in combinations(lines(k,n),2):
        if f==e:continue
        x=F(m-j,e-f)
        if x>0 and val(k,n,x)==m-e*x: out.add(x)
    return out
def test(k,n,t):
    low=F(1,64)
    qs=range(2,n+1)
    sizes={q:tuple(len(range(i,n,q)) for i in range(q)) for q in qs}
    knots={low,F(1)}|cuts(k,n)
    for s in range(1,n):
        knots.update(x/t for x in cuts(k,s))
    knots=sorted(x for x in knots if low<=x<=1)
    D={q:0 for q in qs}
    # Minimum possible individual price integral over ties, independently per q.
    W={q:0 for q in qs}
    delta=val(k,n,low)-val(k,n,F(1))
    for x,y in zip(knots,knots[1:]):
        mid=(x+y)/2
        active=[(m,e,S) for m,e,S in lines(k,n) if m-e*mid==val(k,n,mid)]
        assert len(active)==1
        m,e,S=active[0]
        if e and len(S)>1:C['tied active intervals']+=1
        for q in qs:
            w=min(sum(d%q==0 for d in steps) for steps in S)
            W[q]+=w*(y-x)
            for z in (x,y):
                cap=sum(val(k,s,z*t) for s in sizes[q])
                assert m-cap<=t*z*w
                D[q]=max(D[q],val(k,n,z)-cap)
                C['endpoint tests']+=1
    for q in qs:
        assert D[q]<=t*W[q]
        C['positive gaps']+=int(D[q]>0)
    primes=[q for q in qs if all(q%i for i in range(2,q))]
    b=max(sum(d%q==0 for q in primes) for d in range(1,(n-1)//(k-1)+1))
    assert sum(D[q] for q in primes)<=t*b*delta
    C['families']+=1
for k in (3,4,5):
    for n in range(k,15):
        for t in [F(1),F(3,2),F(3),F(8),F(64)]:test(k,n,t)
print(C)
