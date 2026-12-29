"""Genuine optimizer checks for the mixed-edge bound. Prices in H units."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from program import sites, masks, covers, double
from check import allF, from_pts, sub
from anchors import candidates
from flows import pathcost
from math import comb,log
stats=Counter()

def fractions(B,X,H,k,E):
    R=[f for f in E if f&(B|X)==f]
    V=list(sites(B));gamma=Q(1,4*k)
    # Test a grid beyond halves with zero, intermediate and unit sites.
    for values in product((0,1,2,3),repeat=len(V)):
        d=dict(zip(V,values))
        if any(sum(d[i] for i in sites(f&B))<3 for f in R):continue
        P=from_pts(i for i in V if d[i]==3)
        K=from_pts(i for i in V if d[i] in (1,2))
        rest=[f for f in R if not f&P]
        assert all((f&K).bit_count()>=2 for f in rest)
        L=0
        for f in rest:
            if (f&K).bit_count()>=3 and not f&L:L|=f
        F={f&K for f in rest if not f&L}
        assert all(g.bit_count()==2 for g in F)
        W,D,U,w=double(K&~L,sorted(F))
        assert 2*(P.bit_count()+(L&B).bit_count())+W<=2*(Q(sum(values),3)+L.bit_count()+k*gamma*B.bit_count())
        assert all(f&(P|L|D) or (f&U).bit_count()>=2 for f in R)
        stats['thirds']+=1
        stats['three intermediate']+=int(bool(L))
        stats['exterior charged']+=int(bool(L&X))

def audit(n,k,E,B,X,H,HC,r):
    V=B|X
    R=[f for f in E if f&V==f]
    over={i:max(0,sum(f>>i&1 for f in R)-H) for i in sites(V)}
    excess=sum(over.values())
    gap=HC+len(R)-H*V.bit_count()
    collisions=comb(k,2)*len(R)
    assert gap>=0 and excess**2<=4*gap*collisions
    W=from_pts(i for i,v in over.items() if v)
    for a in [Q(1,2),Q(1,3)]:
        if W.bit_count()<=7:
            save=sum(a**D.bit_count()*(1-a)**(W^D).bit_count()*(sum(1 for f in R if f&D)-H*D.bit_count()) for D in sub(W))
            assert excess*a-collisions*a*a<=save<=gap
            stats['expectations']+=1
    pool=list(candidates(B,X,E))
    best=max(t[0] for t in pool)
    for t,A,U,P,F in pool:
        if t!=best:continue
        S=A|X
        residual=[f for f in R if not f&P]
        u=U.bit_count()
        twice=2*HC-H*(2*S.bit_count()+u)
        assert sum((f&U).bit_count()-2 for f in residual)<=twice+excess
        assert 2*len(residual)>=H*u-twice
        stats['anchors']+=1
        stats['contact']+=int(gap==0 and bool(X))
        stats['negative']+=int(twice<0)
        pairs={f:from_pts(list(sites(f&U))[:2]) for f in residual}
        for L in [0]+[1<<i for i in sites(S|U) if n<=8]:
            surviving={f:g for f,g in pairs.items() if not f&L}
            w=Counter(surviving.values())
            G=sorted(w)
            high=sum(max(0,sum(g>>i&1 for g in surviving.values())-H) for i in sites(U&~L))
            assert high<=excess
            assert H*(S.bit_count()+u)<=HC+len(surviving)+H*L.bit_count()
            Z,D=pathcost(U&~L,G,w,H)
            T=(S|U)&~(L|D)
            assert all(f&T!=f for f in E)
            q=sum(w[g] for g in G if g&D==g)
            assert HC-H*T.bit_count()<=twice+high+2*H*L.bit_count()+q
            assert HC-H*r<=twice+excess+2*H*L.bit_count()+12*H*log(1+2*u)*Z+1e-8
            stats['mixed bound']+=1
    if n<=5:fractions(B,X,H,k,E)
if __name__=='__main__':
    for n in range(5,12):
        for k in (3,4,5):
            E=allF(n,k)
            cnt=[sum(b&f==f for f in E) for b in range(1<<n)]
            r=max(b.bit_count() for b,v in enumerate(cnt) if not v)
            for H in (2,3,4,6):
                scores=[H*b.bit_count()-v for b,v in enumerate(cnt)]
                C=max(scores)
                for B,v in enumerate(scores):
                    if v==C:
                        for X in masks(((1<<n)-1)^B):
                            if not cnt[X]:audit(n,k,E,B,X,H,C,r)
    E=allF(12,4)
    B=from_pts((0,1,2,3,6,7,8,10,11));X=from_pts((4,5,9))
    assert max(2*b.bit_count()-sum(f&b==f for f in E) for b in range(1<<12))==17
    assert 2*B.bit_count()-sum(f&B==f for f in E)==17
    assert max(b.bit_count() for b in range(1<<12) if not any(b&f==f for f in E))==8
    audit(12,4,E,B,X,2,17,8)
    print('contact and projected charge',dict(stats))

