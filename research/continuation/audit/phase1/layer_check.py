#!/usr/bin/env python3
"""Exact rational and finite field tests for LOCAL_OBSTRUCTION.tex.
The n-scale asymptotic comparison remains analytic. The large-parameter
checks use rational enclosures for logarithms, keeping n in power form.
"""
from fractions import Fraction as F
from itertools import product
from math import isqrt
import json
from buffer_check import tags


def memberships():
    trials = 0
    for q,d in ((2,3),(3,3),(5,2)):
        vectors = list(product(range(q),repeat=d))
        directions = vectors[1:]
        def dot(x,y):
            return sum(a*b for a,b in zip(x,y))%q
        for prevlen in range(3):
            for old in product(directions,repeat=prevlen):
                kernel = [x for x in vectors if all(dot(x,y)==0 for y in old)]
                span = {tuple(sum(a*v[t] for a,v in zip(coef,old))%q for t in range(d))
                        for coef in product(range(q),repeat=prevlen)}
                assert len(kernel)*len(span) == q**d
                for new in directions:
                    vals = [dot(x,new) for x in kernel]
                    if new in span:
                        assert set(vals) == {0}
                    else:
                        assert all(vals.count(t)*q==len(kernel) for t in range(q))
                    trials += 1
    return trials


def estimates():
    q = 10**12+39
    assert all(q % d for d in range(2,isqrt(q)+1))
    K = q//100
    # 2.7 < e < 2.75 by Taylor expansion and a geometric bound for the tail.
    assert 10**10 <= K <= q <= 200*K
    assert F(11,4)**22 < K and q < F(27,10)**29
    assert F(27,10)**24 > K
    checks = 0
    for m in (10**13,10**14,10**15):
        a = (100*m+K-1)//K
        D = 2*a
        assert 1 + D*29 < F(m,2000)
        assert F(11,4)**4 < 100
        # (e/100)^a + 2q^-a <= e^(-3a).
        assert (F(11,4)**4/100)**100 + 2*(F(11,4)**3/q)**100 < 1 and a >= 100
        # Check every possible p under the log K bounds.
        for p in range(m//(24*K),1+m//(22*K)):
            assert p >= 2
            assert 4*p-1 >= 3
            assert 3*a >= 300*p*22
            assert (m+1)*(40*m+2) < p*K**3
            assert 300*p > 1+8*p+1
            assert F(1,1)/(1-F(2,K))*(1+F(200,K**7)) < F(10005,10000)
            assert F(2,K*q) <= F(2,100*K*K)
            assert F(9,10*K)**2/F(3,100*K*K) >= 10
            # Even the weakest allowed lower bound for log(Q^D/(8n)).
            assert 22*D - 3 - 12*p*24 > F(m,10**8)
            # Since n >= K^12, upper bounds using n>=K suffice here.
            assert F(1,10*K*q) < F(1,2*max(K,q))
            checks += 1
    return {'parameter_checks':checks,'prime':q}


if __name__ == '__main__':
    print(json.dumps(dict(status='passed',span_tests=memberships(),
        projection_checks=sum(tags(n,r,q) for n,r,q in ((4,2,3),(5,3,5),(8,3,7))),
        **estimates()),indent=2))
