#!/usr/bin/env python3
"""Exact shifted midpoint and binomial checks for UNIVERSAL.tex."""
from fractions import Fraction as F
from itertools import product
from math import comb,isqrt
import json

def norm(x):
    return [F(t,sum(x)) for t in x]

def trials():
    count = 0
    shifts = 0
    polys = 0
    for n in range(9,32,2):
        g = range(n)
        for s in range(isqrt(n)+2, n//2+2):
            for seed in (1,2):
                A = {(seed*x+2)%n for x in range(s)}
                psi = norm([(10+(x+seed)%2) * int(x in A) for x in g])
                f = [n*y-1 for y in psi]
                d = n * max(psi)**2
                assert d<1
                mids = set(g)-{(x+y)%n for x in A for y in A if x!=y}
                if not mids:
                    continue
                gamma = F(len(mids),n)
                X = [sum(f[x]*f[(h-x)%n] for x in g)/n for h in g]
                Z = [sum(f[x]*f[(x+h)%n] for x in g)/n for h in g]
                assert all(X[h]<= -1+d for h in mids)
                for P in (norm([int(x==s) for x in g]),
                          norm([int(x in A) for x in g]),
                          norm([1+((x+s)*seed)**2%7 for x in g])):
                    p = [sum(P[x]*P[(x+h)%n] for x in g) for h in g]
                    mt = [sum(p[h] for h in g if (t+h)%n in mids) for t in g]
                    assert sum(mt)==n*gamma
                    t = mt.index(max(mt))
                    assert mt[t]>=gamma
                    shifts+=1
                    moments=[]
                    for j in range(10):
                        xj = sum(p[h]*X[(h+t)%n]**j for h in g)
                        zj = sum(p[h]*Z[h]**j for h in g)
                        assert abs(xj) <= zj
                        if j%2==0:
                            assert xj>=gamma*(1-d)**j
                        moments.append(zj)
                        count+=1
                    for q in (1,3,5,7,9):
                        b = sum(p[h]*(1+Z[h])**q for h in g)
                        assert b==sum(comb(q,j)*moments[j] for j in range(q+1))
                        assert b>=1-gamma+gamma*((2-d)**q+d**q)/2
                        polys+=1
    return {'phase_choices':shifts,'moment_pairs':count,'binomial_checks':polys}

def explicit():
    # log 2 = 2 atanh(1/3). The partial sum is a rigorous lower bound.
    l2 = 2 * sum(F(1,3**j*j) for j in range(1,16,2))
    assert l2-F(1,3)>F(359,1000)
    checks=0
    for L in (4096,10**4,10**6,10**8):
        q = 3*L+1
        # d<=e^(-2L)<=L^(-2), log(1−d/2)>=−d, log4<2.
        logb = l2-F(1,L**2)-F(L+2,q)
        assert logb>=F(359,1000)
        # e^(−q/4000) <= e^(−9) < 1/7000 for L>=12000, tending to zero.
        if L>=12000:
            assert F(q,4000)>9 and F(27,10)**9 > 7000
            assert logb - F(5,10000)-F(1,6999) > F(358,1000)
        score = F(358,1000)-F(q*L+1,10*L*L)-F(1,1000)
        assert score>F(44,1000)
        checks+=1
    return checks

if __name__=='__main__':
    print(json.dumps(dict(status="passed",explicit_cases=explicit(),**trials()),indent=2))

