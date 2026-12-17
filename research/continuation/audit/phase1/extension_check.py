#!/usr/bin/env python3
"""Exact support calculations for PREDICTION_EXTENSION and TWO_SHIFTS."""
from fractions import Fraction as R
from itertools import product
from collections import Counter
from threshold_check import ln
from predictive_check import normalize
import json

def rates():
    cases=0
    for u,eta in product((R(1),R(19),R(10**12),R(10**100)),
                          (R(1,10**10),R(1,10**18),R(1,10**60))):
        w=u/eta; lo,hi=ln(w)
        H0=100*(u*u+hi)/eta
        r=1/(100*w*w)
        t=r/4
        assert 100*u*w<=H0<=w*w
        for H in (H0,w*w,w**40):
            delta=1/(1000*w); eps=w**-16
            k=H*u/(10*w*w)
            assert 20*u*(2*delta+4*u/H)<eta
            assert 5*H*u*w*w+2<=H**4
            assert (1+6*ln(H)[1])/H<=R(13,100)*eta
            assert delta+(1+6*ln(H)[1])/H+12*r*u<=3*eta
            assert 8*r*5*H*u+k+R(2,1000)*H*u/(lo*w*w)<H*u/(w*w)
            assert 2*r*5*H*u+k<=R(1,5)*H*u/(w*w)
            assert H/w>=100
            assert 14*eps<=k
            assert 4*eps+4*eps/H<=delta/2 and w**-4<delta/4
            assert (20*u/delta+1)*t<1/2
            maxR2=1/(10**6*w*w*lo)
            assert t/(3*maxR2)>=800*lo
            assert (800*lo-2)*ln(R(2))[0]-ln(R(2))[1]>20*hi
            assert 1/(2/t+6)>=t/3
            assert t/(1+t-R(1,4))<=r
            for theta in (w**-6/4,w**-30,w**-300):
                rad2=theta*w**-18
                assert 24*rad2/theta<=eps
                assert 2*rad2+2*w**6*rad2<=eps
                assert (20*u*w**4+1)*theta<1/2
                assert 1/(2/theta+6)>=theta/3
                assert 4*65*R(100,96)<300
                assert (24*10**6*H*u*hi+ln(R(2))[1])/R(96,100)<3*10**7*H*u*lo
                cases+=1
    return cases

def localized():
    # E free, exact second-norm convexity and divergence split identity.
    from predictive_check import kladd,addlog,combination
    trials=0
    for n,seed in product(range(3,9),range(1,5)):
        p=normalize([1+(i*seed+2)%7 for i in range(n)])
        q=normalize([1+(i+3*seed)%5 for i in range(n)])
        f=[R((i*i+seed)%11,9) for i in range(n)]
        for j in range(1,n):
            a=sum(p[:j])
            x=normalize(p[:j]); y=normalize(p[j:])
            px=x+[R(0)]*(n-j)
            py=[R(0)]*j+y
            D=Counter(); E=Counter(); W=Counter()
            kladd(D,p,q,R(1))
            kladd(E,px,q,a)
            kladd(E,py,q,1-a)
            addlog(W,a,a); addlog(W,1-a,1-a)
            assert not combination((1,D),(-1,E),(-1,W))
            def moment(z):
                return sum(u*v for u,v in zip(z,f))**2
            assert moment(p)<=a*moment(px)+(1-a)*moment(py)
            trials+=1
    return trials

def triangular():
    # Include large negative increments and nonuniform costs.
    trials=0
    for n,seed in product(range(1,41),range(1,20)):
        A=[R((seed*i*i+7)%17) for i in range(2*n+1)]
        D=max(sum(A[:j])/j for j in range(1,2*n+2))
        e=[D-a for a in A]
        K=[sum(e[:i]) for i in range(2*n+2)]
        J=[e[i]-e[i+1] for i in range(2*n)]
        assert min(K)>=0
        mass=n*(n+1)//2
        assert sum((2*n-i)*J[i] for i in range(n,2*n))==n*e[n]+K[n+1]-K[2*n+1]
        assert sum((2*n-i)*A[i] for i in range(n,2*n))<=4*mass*D
        trials+=1
    return trials

def scalar():
    assert R(19,10)*ln(R(1988,1110))[0]>1-ln(R(99,200))[0]/10
    assert R(2,2**10)<R(1,100)
    return 2

if __name__=='__main__':
    print(json.dumps(dict(status='passed',scale_cases=rates(),
       localization_cases=localized(),triangular_sums=triangular(),prices=scalar()),
       indent=2))

