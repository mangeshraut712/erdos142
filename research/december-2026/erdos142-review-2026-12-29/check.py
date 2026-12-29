from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
from collections import Counter

counts=Counter()
for k in range(3,7):
    prices=(1,2,3,4,8,16,32)
    best={w:[0] for w in prices}
    for n in range(1,17):
        masks=[sum(1<<(n-1-i*d) for i in range(1,k)) for d in range(1,(n-1)//(k-1)+1)]
        if n==1: edges=[0]
        edges += [e+sum(s&m==m for m in masks) for s,e in enumerate(edges)]
        profile={}
        for s,e in enumerate(edges):
            j=s.bit_count()
            profile[j]=min(profile.get(j,e),e)
        for w in prices:
            best[w].append(max(Q(w*j-e,w) for j,e in profile.items()))
        assert best[1][-1]==max(j for j,e in profile.items() if not e)
        counts['ranks']+=1
        for y in range(1,n+1):
            for v,w in combinations(prices,2):
                assert ((n+y-1)//y)*best[v][y]>=best[w][n]*(1-(Q(w,v)-1)/(k-1))
                counts['transfer']+=1
        r=best[1]
        for K in range(2,n+1):
            tests=set(range(1,n//K+1))|{(n+j-1)//j for j in range(2,n+2)}
            lower=min(Q(r[l],l) for l in tests)
            g=r[(n+1)//2]
            assert 1-Q(r[n],2*g)>=1-r[n]/(n*lower)
            counts['halving']+=1
            for q in range(2,n+1):
                R=sum(r[len(range(i,n,q))] for i in range(q))
                assert R>=n*lower-(q if q<2*K else 0)
                counts['rows']+=1
                if R<n*lower:
                    if not counts['floor_loss_examples']:
                        print('First rounding loss k,n,K,q,R,n*lower',k,n,K,q,R,n*lower)
                    counts['floor_loss_examples']+=1
for x in range(1,201):
    for i in range(1,x+1):
        u=(x+i-1)//i
        for j in range(2,u+2):
            assert (u+j-1)//j==(x+i*j-1)//(i*j)
            counts['rounding']+=1
print(dict(counts))
