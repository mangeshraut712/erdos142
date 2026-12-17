#!/usr/bin/env python3
"""Rational threshold certificates and constant checks in THRESHOLD.tex."""
from fractions import Fraction as R
from math import factorial
from itertools import product
import json

def series_half(x):
    # For 1<=x<=2, use positive atanh expansion with rigorous tail.
    assert 1<=x<=2
    z = (x-1)/(x+1)
    lo = 2*sum(z**j/j for j in range(1,20,2))
    hi = lo + 2*z**21/(21*(1-z*z))
    return lo,hi

l2,u2 = series_half(R(2))

def ln(x):
    if x<1:
        a,b = ln(1/x)
        return -b,-a
    k = x.numerator.bit_length()-x.denominator.bit_length()
    if 2**k>x:
        k-=1
    a,b = series_half(x/(2**k))
    return a+k*l2,b+k*u2

def trial(probs,u,s):
    B = sum(p*x*x for p,x in zip(probs,u))
    assert sum(probs)==sum(p*x for p,x in zip(probs,u))==sum(p*x for p,x in zip(probs,s))==1
    assert ln(B)[0] >= R(4,100)
    assert ln(sum(p*x**4 for p,x in zip(probs,s)))[1] <= R(8,1000)
    win = False
    tail1 = tail2 = prev = R(0)
    for t in sorted(set(u)):
        P = sum(p*y for p,x,y in zip(probs,u,s) if x>=t)
        Q = sum(p*x for p,x in zip(probs,u) if x>=t)
        tail1 += (t-prev)*P
        tail2 += (t-prev)*Q
        if t>0 and ln(Q)[0] >= R(11,1000)+ln(B)[1]/10 + R(4999,5000)*ln(P+R(1,10**40))[1]:
            win=True
        prev=t
    assert tail1 == sum(p*x*y for p,x,y in zip(probs,u,s))
    assert tail2 == B
    assert win

def cases():
    count=0
    for K,h,slope in product((3,7,10,30,100,10**3,10**6,10**10),(1,2,3),(0,1,2)):
        # Squares stay separated as the support fraction becomes tiny.
        p = R(1,K*K)
        hi = R(1)+R(K,h)
        lo = (1-p*hi)/(1-p)
        Shi = R(1)+R(slope,1000)
        Slo = (1-p*Shi)/(1-p)
        trial([p,1-p],[hi,lo],[Shi,Slo])
        count+=1
    return count

def constants():
    assert ln(R(9))[1] <= R(22,10)
    assert ln(R(999,1000))[0] >= -R(11,10000)
    assert R(9999,10000)**2 > R(999,1000)
    c=R(1,10000)
    assert R(495,1000)*R(4,100)-R(11,20000)-R(2,1000)-8*c*R(22,10)-2*c > R(11,1000)+R(4,1000)
    assert 1-R(13,10)*(1-2*c)<0
    return 5

if __name__=='__main__':
    print(json.dumps(dict(status='passed',threshold_cases=cases(),
                          constant_checks=constants()),indent=2))

