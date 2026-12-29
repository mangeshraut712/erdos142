from fractions import Fraction as Q
from collections import Counter
from functools import lru_cache
counts=Counter()
for k in range(3,7):
    profiles=[{0:0}]
    edges=[[]]
    @lru_cache(None)
    def score(n,w):
        return max(m-(1-w)*p for m,p in profiles[n].items())
    for N in range(1,15):
        masks=[(sum(1<<(N-1-i*d) for i in range(1,k)),d) for d in range(1,(N-1)//(k-1)+1)]
        edges+=[a+[(N-1-(k-1)*d,d) for mask,d in masks if mask&s==mask] for s,a in enumerate(edges)]
        best={}
        for s,a in enumerate(edges):
            m=s.bit_count()
            best[m]=min(best.get(m,N*N),len(a))
        profiles.append(best)
        if N<k:continue
        r=score(N,Q(0))
        grid=[Q(0),Q(1,8),Q(1,3),Q(7,16),Q(3,4)]
        for w in grid[:-1]:
            for m,p in best.items():
                if m-(1-w)*p!=score(N,w):continue
                d=r-m+p
                eta=score(N,w)/r-1
                assert w*p>=eta*r and d/r<=(w-(k-1)*eta)/(k-1+w)
                for w1 in grid[:-1]:
                    if w1>w:
                        assert (w1-w)*p<=score(N,w1)-r
                        counts['sparse']+=1
                counts['deficit']+=1
        for s,a in enumerate(edges):
            p=len(a)
            if not p or len({x+i*d for x,d in a for i in range(k)})!=k*p:continue
            m=s.bit_count()
            if m<r:continue
            counts['sources']+=1
            qs=[1<<i for i in range(N.bit_length()+1)]
            D={j:sum(d%j==0 for x,d in a) for j in range(2,N+1)}
            for q in qs:
                n=(N+q-1)//q
                g=score(n,Q(0))
                c=sum(x//n!=(x+(k-1)*d)//n for x,d in a)
                for w in grid:
                    assert q*score(n,w)>=m-(1-w)*(p-c)
                    counts['rows']+=1
                for j,u in D.items():
                    assert (q+j)*g>=m-u
                    counts['divisors']+=1
print(dict(counts))
