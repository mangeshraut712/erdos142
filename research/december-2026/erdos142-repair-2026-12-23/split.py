"""No hull or root extraction in this audit. For omitted sizes give
one rational price violating a lower AND upper size constraint, which
excludes every price by monotonicity. Use published masks as witnesses
only for retained sizes."""
from pathlib import Path
from collections import Counter,defaultdict
from fractions import Fraction as Q
prices={}
profiles=defaultdict(list)
cuts={3:52,4:48,5:58,6:58,7:62}
for k,nmax in cuts.items():
    for row in Path('front3' if k==3 else 'long'+str(k)).read_text().splitlines():
        i,n,j,g,x=map(int,row.split())
        assert i==k
        if n<=nmax:
            assert j==len(profiles[k,n])
            profiles[k,n].append(g)
    assert all(len(profiles[k,n])==n+1 for n in range(1,nmax+1))
with open('range') as f:
    for i,line in enumerate(f):
        if i%4==1:
            k,n,t,B,e,v,D,*_=map(int,line.split())
            assert profiles[k,n][B.bit_count()]==e
            prices[2,k,n,B.bit_count()]=Q(v,D)
for line in open('cubic.mask'):
    k,n,m,e,b,v,_=line.split()
    prices[3,int(k),int(n),int(m)]=Q(v)
for power in (2,3,4):
    C=Counter()
    for (k,n),G in profiles.items():
        for m,e in enumerate(G[:-1]):
            if not e:continue
            A=power*e
            def failure(u,d,indices):
                val=(A*d)**power
                return next((j for j in indices if e*max(0,A*d+(j-m)*u)**power>G[j]*val),None)
            if (power,k,n,m) in prices:
                v=prices[power,k,n,m]
                assert v>1 and failure(v.numerator,v.denominator,range(n+1)) is None
                C[k,'in']+=1
                continue
            d=2**42; a=0;b=d*(n+1)**4
            while a+1<b:
                u=(a+b)//2
                low=failure(u,d,range(m-1,-1,-1))
                high=failure(u,d,range(m+1,n+1))
                if low is not None and high is not None:break
                assert low is not None or high is not None,(k,n,m,power,Q(u,d))
                if low is None:b=u
                else:a=u
            else:raise AssertionError((power,k,n,m,'unresolved'))
            C[k,'out']+=1
    print(power,'accept',sum(C[k,'in'] for k in cuts),'reject',sum(C[k,'out'] for k in cuts),C)
