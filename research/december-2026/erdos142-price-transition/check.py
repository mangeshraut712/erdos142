from fractions import Fraction as Q
from collections import Counter
from functools import lru_cache
counts=Counter()
for k in range(3,7):
    profiles=[{0:0}]
    edges=[[]]
    @lru_cache(None)
    def optimum(n,z):
        return max((m-(1-z)*p) for m,p in profiles[n].items())
    def winners(n,z):
        return [(m,p) for m,p in profiles[n].items() if m-(1-z)*p==optimum(n,z)]
    for N in range(1,17):
        masks=[(sum(1<<(N-1-i*d) for i in range(1,k)),d) for d in range(1,(N-1)//(k-1)+1)]
        edges+=[a+[(N-1-(k-1)*d,d) for mask,d in masks if mask&s==mask] for s,a in enumerate(edges)]
        best={}
        for s,a in enumerate(edges):
            m=s.bit_count()
            best[m]=min(best.get(m,N*N),len(a))
        profiles.append(best)
        n=(N+1)//2
        r=optimum(N,Q(0))
        g=optimum(n,Q(0))
        G=2*g-r
        P=r/(k-1)
        grid={Q(i,16) for i in range(8)}
        if 0<G/P<Q(1,2):
            grid.add(G/P)
            counts['critical_lengths']+=1
        for z in sorted(grid):
            C=optimum(N,z)
            F=optimum(n,z)
            S=2*F-C
            assert S>=0
            for s,a in enumerate(edges):
                if s.bit_count()*z.denominator-(z.denominator-z.numerator)*len(a)!=C*z.denominator:continue
                p=len(a)
                assert len({x+i*d for x,d in a for i in range(k)})==k*p
                assert (1-z)*max(sum(d%2 for x,d in a),sum(x<n<=x+(k-1)*d for x,d in a))<=S
                counts['masks']+=1
            for m,p in winners(N,z):
                d=r-m+p
                assert d>=0 and (k-1)*p<=r-d
                assert S==G-z*P+z*(P-p)+d+2*(F-g)
                counts['identities']+=1
                for w in grid-{z}:
                    for _,pn in winners(n,w):
                        if w<z:
                            assert (z-w)*pn<=F-g
                            counts['below']+=1
                        else:
                            assert (w-z)*pn>=(w*p-d-G)/2-(F-g)
                            counts['above']+=1
print(dict(counts))
