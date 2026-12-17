"""Checks for four_fold.tex using integer/rational arithmetic."""
from fractions import Fraction as F
from itertools import product
from math import isqrt
import json
assert __debug__

def log(t):
    assert 0<t
    if t<1:
        a,b=log(1/t)
        return -b,-a
    if t>2:
        a,b=log(t/2)
        c,d=log(F(2))
        return a+c,b+d
    y=(t-1)/(t+1)
    a=2*sum(y**j/j for j in range(1,64,2))
    b=a+2*y**65/(65*(1-y*y))
    return a,b

def exp(t):
    if t<0:
        a,b=exp(-t)
        return 1/b,1/a
    assert 0<=t<3
    u=s=F(1)
    for i in range(1,42):
        u*=t/i;s+=u
    return s,s+u/12

def H(x):return -x*log(x)[0]-(1-x)*log(1-x)[0]
def checks():
    p=F('.491')
    q=F('.018')
    g=F('.00016')
    t=F('1.8167')
    assert 2*p+q==1
    assert log(F(2))[0]-H(p)>F('.000161')
    assert H(q)<F('.09015')<t/20
    assert (1-q)/q>exp(t)[1]
    D=F('.8021347842')
    assert D*exp(t/40)[1]<F('.839406')
    p=F('2.15')
    v=(exp((p-g)/3)[1]*(1-exp(-p)[0])/p)
    assert v<F('.841390')
    x,y=log(1/F('.841390'))
    l=isqrt(int(8*x*10**20))
    assert F(l,10**10)**2<8*x<=8*y<F(l+1,10**10)**2
    return [int(v*10**10)+1,int(H(q)*10**10)+1,l,l+1]

def blocks():
    # All nonempty projected supports C in dimensions one and two,
    # all nonempty top lifts at a given c.  Check blockwise evaluation.
    count=entries=0
    for n in (1,2,3):
        N=2**n
        for C in range(1,1<<N):
            for u in range(N):
                if C>>u&1:
                    for w1,w2 in product(range(N),repeat=2):
                        v=w1^w2^u
                        for j in range(n):
                            assert (((u>>j&1)+2*(w1>>j&1)+(u>>j&1)+2*(w2>>j&1))%4==2*(v>>j&1))
                        # Sending the diagonal variable to one and every
                        # other variable to zero still gives the identity.
                        assert (v==u and C>>v&1)==(w1==w2)
                        entries+=1
                    count+=1
    return count,entries

def primality_cases():
    # Coefficient test for q=2p.  The parity condition is necessary
    # even when the field condition holds.
    totals=[]
    for p in (3,5,7,11,13,17,19):
        count=0
        for x,z,y in product(range(2*p),range(2*p),range(p)):
            t=(x+z-2*y)%p
            mask=(1-pow(t,p-1,p))*int((x-z)%2==0)
            assert mask==int((x+z-2*y)%(2*p)==0)
            count+=1
        totals.append(count)
    return totals

print(json.dumps(dict(bounds=checks(),lift_tests=blocks(),prime_tests=primality_cases()),indent=2,sort_keys=True))
