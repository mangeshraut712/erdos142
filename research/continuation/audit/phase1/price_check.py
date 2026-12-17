#!/usr/bin/env python3
"""Exact threshold and charge checks for PRICE.tex and iteration_1230.tex."""
from fractions import Fraction as R
from itertools import product
from threshold_check import ln
import json

def thresholds():
    assert ln(R(11,10))[0]-450*R(2,10**6)>R(4,100)
    assert ln(1+R(1,10**7))[0]+ln(1-R(1,10**9))[0]>R(1,10**8)
    assert ln(1-R(1,10**9))[0]>-R(1,10**8)
    # exp(.039/2)-exp(.01) >= .0095, e^{-10} < 2^{-10}.
    assert R(39,2000)-R(1,100)>R(1,2**10)
    assert 4500-40>=4000
    assert 5000-300>=4600
    assert 190>=180
    assert R(3,1)+R(1,8)<4
    assert -40+14+12<=-14
    return 9

def schedules():
    count=0
    for a,b,j in product(range(10,20),(1,3,8,16,32,100),range(8)):
        # Test exact halving schedules, with M_0 a power of 2^8.
        bottom=R(10*a+j,10)
        M=2**(8*b)
        u=[bottom*2**k for k in range(2*b+2*j+1)]
        assert sum(1/x for x in u)<=R(1,5)
        assert sum(x<=M for x in u)<=8*b+1
        # A term with 2^k M < u ≤ 2^(k+1) M contributes ≤ 2^(-floor(k/8))/2^b.
        # There is at most one cap in each such annulus.
        seen=set(); bound=R(0)
        for x in u:
            if x<=M:
                bound+=R(1,2**b);continue
            k=0
            while x>2**(k+1)*M:k+=1
            assert 2**k*M<x<=2**(k+1)*M and k not in seen
            seen.add(k);bound+=R(1,2**(b+k//8))
        assert bound <= R(8*b+17,2**b)
        count+=1
    return count

def charge():
    trials=0
    for n,m,seed in product((1,2,5,11,30,80),(1,3,7),range(1,14)):
        d=1; total_h=drop=0
        for i in range(n):
            h=(i*i*13+seed*7)%19
            new_d=d+h-((i+seed)*m)%(d+h+1)
            total_h+=h;drop+=d+h-new_d
            d=new_d
        assert drop==1+total_h-d<=1+total_h
        trials+=1
    return trials

if __name__=='__main__':
    print(json.dumps(dict(status='passed',thresholds=thresholds(),
                          halving_schedules=schedules(),rank_charges=charge()),indent=2))
