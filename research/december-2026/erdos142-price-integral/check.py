from fractions import Fraction as Q
from collections import Counter
from math import log, isclose
counts=Counter()
H=Q(16)
for k in range(3,6):
    edges=[[]]
    profiles=[{}]
    for N in range(1,15):
        masks=[(sum(1<<(N-1-i*d) for i in range(1,k)),d) for d in range(1,(N-1)//(k-1)+1)]
        edges+=[a+[(N-1-(k-1)*d,d) for mask,d in masks if mask&s==mask] for s,a in enumerate(edges)]
        best={}
        for s,a in enumerate(edges):
            m=s.bit_count()
            best[m]=min(best.get(m,N*N),len(a))
        profiles.append(best)
        def score(n,t):
            return Q(max(m*t.numerator-e*t.denominator for m,e in profiles[n].items()),t.numerator)
        if N<k: continue
        # All upper envelope changes are among the pairwise intersections.
        knots={Q(1),H}
        for m,e in best.items():
            for j,f in best.items():
                if m>j:
                    t=Q(e-f,m-j)
                    if 1<t<H and m-Q(e,t)==score(N,t):knots.add(t)
        times=sorted(knots)
        total=0
        for l,r in zip(times,times[1:]):
            mid=(l+r)/2
            C=score(N,mid)
            winners=[(m,e) for m,e in best.items() if m-e/mid==C]
            assert len(winners)==1
            m,e=winners[0]
            assert m-e/l==score(N,l) and m-e/r==score(N,r)
            total+=log(float((m-e/r)/(m-e/l)))
            counts['segments']+=1
        assert isclose(total,log(float(score(N,H)/score(N,Q(1)))),abs_tol=1e-12)
        for t in times+[(a+b)/2 for a,b in zip(times,times[1:])]:
            C=score(N,t)
            wins=[a for s,a in enumerate(edges) if s.bit_count()*t.numerator-len(a)*t.denominator==C*t.numerator]
            assert wins
            counts['prices']+=1
            counts['ties']+=len(wins)>1
            for a in wins:
                e=len(a)
                assert (k-1)*e<=t*C
                n=(N+1)//2
                bad=sum(d%2==1 or x<n<=x+(k-1)*d for x,d in a)
                assert 2*score(n,t)>=C+bad/(2*t)
                counts['halves']+=1
                if not e:continue
                nondiv=[sum(d%j!=0 for x,d in a) for j in range(2,N+1)]
                for q in range(2,N+1):
                    assert q*score((N+q-1)//q,t)>=C+max(nondiv[:q-1])/(2*t)
                    counts['stride_maxima']+=1
print(dict(counts))
