#!/usr/bin/env python3
"""Numerical-free parameter and overflow checks for BROAD.tex."""
from fractions import Fraction as F
from collections import Counter
from random import Random
from math import ceil
from tree_columns_check import width
from threshold_check import ln
import json

def scalar(c):
    for a in range(2,1001):
        q=(F(1+a*a,4**a))**8
        assert q<=F(1,2**(2*a))
        assert 1-q+q*2**a<=2
        assert 1+F(2,(2*a)**4)*(1+F(1,a))**a<=1+F(1,a)
        c['rank_boosts']+=1
        c['moment_bounds']+=2
    for a in (2,3,4,7,8,17,33,100,200,1000):
        la=ln(F(2*a))[1]
        total=0; path=2
        for s in range(1,101):
            rho=F(1,32*width(s))
            local=256*a+ceil(8*la/rho)
            extra=ceil(8*s*la/rho)
            total=total*a+local
            path+=local
            # Conservative uniform bounds, including the root reserve.
            assert total+extra<=100000*a**s
            assert (path+extra)**2<=100000**2*((a*s)**2+s**3*la**2)
            c['slot_bounds']+=2

def requests(c):
    rng=Random(1422026)
    for a in range(2,10):
        for s in range(1,6):
            if a**s>5000: continue
            size=(a**s-1)//(a-1)
            for r in range(48):
                demand=[rng.choice((0,a)) for _ in range(size)]
                coins=[rng.randrange(a+2) for _ in range(size)]
                R=[0]*(size*a+1)
                for i in reversed(range(size)):
                    R[i]=max(0,demand[i]+sum(R[i*a+1:i*a+a+1])-coins[i])
                for order in (0,1):
                    slots=coins.copy()
                    pending=[0]; upper=0
                    while pending:
                        i=pending.pop(-order)
                        left=demand[i]
                        j=i
                        while left:
                            k=min(slots[j],left)
                            slots[j]-=k; left-=k
                            if not j: upper+=left;break
                            j=(j-1)//a
                        pending.extend(range(i*a+1,min(size,i*a+a+1)))
                        c["node_requests"]+=1
                    assert upper==R[0]
                    c["overflow_cases"]+=1

if __name__=="__main__":
    c=Counter()
    scalar(c);requests(c)
    print(json.dumps(dict(status="passed",**c),indent=2))
