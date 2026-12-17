#!/usr/bin/env python3
"""Rational and integer tests for shell_1235.tex and SHARP_SCALE.tex.

Modular Parseval uses formal sums of roots of unity.
The digit cylinder comparison uses a decreasing rational test function.
All scalar moment and completion identities are exact.
"""
from collections import Counter
from fractions import Fraction as R
from itertools import product
from math import isqrt
import json
from threshold_check import ln

def first_prime_after(n):
    while True:
        n+=1
        if all(n%k for k in range(2,isqrt(n)+1)):return n

def digits():
    counts=Counter()
    for B,d in product((2,3,4,5,6),(1,2,3)):
        N=B**d
        P=first_prime_after(10*N)
        assert P<20*N
        digit_bound=[R(4)/(1+1000*R(min(j,B-1-j),B)**2) for j in range(B)]
        def env(k):
            a=R(1)
            for i in range(d):
                h=(k*B**i)%P
                a*=4/(1+1000*R(min(h,P-h),P)**2)
            return a
        bounds={}
        for word in product(range(B),repeat=d):
            k=sum(j*B**(d-i-1) for i,j in enumerate(word))
            q=R(1)
            for j in word:q*=digit_bound[j]
            bounds[k]=q
        assert sum(bounds.values())==sum(digit_bound)**d
        vals=[env(k) for k in range(P)]
        assert max(Counter(k*N//P for k in range(P)).values())<=R(2*P,N)
        assert all(v<=bounds[k*N//P] for k,v in enumerate(vals))
        assert sum(vals)<=2*P*(sum(digit_bound)/B)**d
        for m in (-2,-1,1,2):
            assert sum(vals[(k*m)%P] for k in range(P))==sum(vals)
        counts['envelope_samples']+=P
        counts['digit_products']+=1
    return counts

def mask_parseval():
    counts=Counter()
    for N in (5,7,13,16):
        P=first_prime_after(10*N)
        for order in (range(1,N+1),range(N,0,-1)):
            T=[]
            for x in order:
                V=T+[x]
                if not any(a+c==2*b and a!=c for a,b,c in product(V,repeat=3)):T=V
            assert all((a+c-2*b)%P or a==b==c for a,b,c in product(T,repeat=3))
            for k in (1,2,P//2,P-1):
                formal=Counter()
                for m in range(1,P):
                    H=[(x*pow(m,-1,P))%P for x in T]
                    for x,y in product(H,repeat=2):formal[(k*(x-y))%P]+=1
                assert all(formal[j]==len(T)*(len(T)-1) for j in range(1,P))
                # The sum of the nonconstant roots is -1.
                val=R(formal[0]-formal[1],P**2*(P-1))
                delta=R(len(T),P)
                assert val==delta*(1-delta)/(P-1)<=2*delta/P
                counts['mask_parseval']+=1
    return counts

def completions():
    counts=Counter()
    for x,a,t,sgn in product((R(0),R(1,3),R(-900,7)),
         (R(-2,3),R(0),R(10**30)),(R(1,10**9),R(1),R(2),R(2*10**8)),(-1,1)):
        beta=R(sgn,10**12)
        z=1-2*t*beta
        assert -(x-a)**2/(2*t)+beta*(x*x-a*a)==(
            -(x-a/z)**2/(2*t/z)+2*t*beta**2*a*a/z)
        counts['tilt_identities']+=1
    for v,s,x,y,k in product((R(1),R(5,4)),(R(1,10**16),R(1,10**30),R(1,2)),
             (R(-19),R(0),R(30,7)),(R(4),R(1,3),R(-8)),(-2,-1,1,2)):
        u=1/(1/s+k*k/v)
        center=u*k*x/v
        assert (x-k*y)**2/v+y*y/s==(x*x/(v+k*k*s)+(y-center)**2/u)
        assert u*(v+k*k*s)==v*s and u>=s/5
        counts['signed_convolutions']+=1
    return counts

def pairs():
    counts=Counter()
    for root,m,a,b in product((1,2,3,10,100,10**9),(1,10,10**8),(1,10**8),(1,10**8)):
        d=root**2;q=R(2*m+8*a+8*b,10**16*root)
        v=1+q;r=(1+q)/(1+2*q)
        assert 1/r+1/v==2 and v*r==1+q*q/(1+2*q)
        assert R(1,2)<r<=1 and d*q*q/2<=R(2,10**14)
        assert (1-R(3,10**14))/(1+R(1,10**10))>=1-R(2,10**10)
        counts['variance_pairs']+=1
    for step,x in product((8,9,10,21,100,500),range(-500,501,5)):
        good=[j for j in range(1,180) if abs(x+step*j)<=200]
        assert len(good)<=51
        counts['radius_counts']+=1
    assert R(51,10**8)*(1+R(1,10**12))+R(1,10**15)<R(1,10**6)*(1-R(1,10**12))
    assert 2*R(1,2**60)<R(1,10**15)
    assert (1+R(1,10**12))/(1-R(1,10**12))<1+R(1,10**11)
    assert ln(1+R(1,10**10))[0]>R(1,10**11)
    assert R(9994,2)>4900>R(5300,2)
    assert 2*2**2+4*2*4==40
    counts['shell_margins']=6
    return counts

def spheres():
    counts=Counter()
    for m,d in product((2,3,4),(2,3,4)):
        B=2*m; N=B**d
        levels=Counter(sum(i*i for i in x) for x in product(range(m),repeat=d))
        best=max(levels,key=levels.get)
        T={1+sum(k*B**j for j,k in enumerate(x))
            for x in product(range(m),repeat=d) if sum(i*i for i in x)==best}
        assert len(T)==levels[best] and len(T)*(1+d*m*m)>=m**d
        assert min(T)>=1 and max(T)<=N
        assert all(a==b or 2*b-a not in T for a,b in product(T,repeat=2))
        counts['behrend_levels']+=1
    return counts

if __name__=='__main__':
    result=digits()+mask_parseval()+completions()+pairs()+spheres()
    print(json.dumps(dict(status='passed',**result),indent=2))
