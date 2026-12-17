#!/usr/bin/env python3
"""Transfer tests. All constants and modular identities use rational arithmetic."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt, prod
from random import Random
import json


def estimates():
    d0, d, e = Q(1,10**42), Q(1,10**36), Q(1,10**51)
    C = 10**10000
    rho = d/1000
    # CB and neighborhood scales. e is the regularity epsilon.
    assert e == d0/10**9
    assert (2*10**6/d0)**180 * 2 < C
    assert (10**6/d0)**180 * 2 < C
    assert Q(8,3)**100 >= 1/d0   # exp(1) > 8/3
    assert 3*(rho+(1+rho)*e) <= d
    assert Q(30001,C) <= d0
    assert Q(200*40+2,C) <= Q(1,100)
    # log(1+d) >= d-d^2/2, log(1+rho+d0) <= rho+d0.
    assert d-d*d/2 >= 9*d/10
    assert d-d*d/2-3*e-2*(rho+d0)-d0 >= d0
    assert d-d*d/2-3*e-(rho+d0)-d0-d0/2 >= d/2
    assert d/2-2*d0 >= d/3000
    assert rho-rho*rho/2 >= d/3000
    # exp(1)<11/4 gives 3/2 log 2-1/2>6/10 log 2.
    assert Q(11,4)**5 < 2**9
    # log(.999)>-2/1000. T>1/4 suffices for all remaining estimates.
    T, s = Q(1,4), 4
    assert Q(2,1000)+3*e/s+(rho+d0)+T/100+d0/s < T/8
    assert 3*T/4-2*d0 > T/2
    # Worst collar ratios after two regularizations.
    for lam in (Q(1,100),Q(1,10**9),Q(1,10**100)):
        a = lam/100
        assert 6*a*a + 2*a <= lam
        assert 2*a <= lam/8
        assert 2*(a+a**3) <= lam/4
        assert 4*a**3 <= lam/4
        assert 2*a**3 <= lam/4
    # The product estimate implies T >= log(k*s)/40.
    count = 0
    for s in range(4,104,2):
        for k in (16,17,29,100,1989):
            pi = prod(Q(k*isqrt(2*i),4) for i in range(1,s//2))
            assert pi**40 >= (k*s)**s
            assert pi**4 >= 4**s
            count += 1
    return count


def modular(n):
    rng = Random(998+n)
    half = pow(2,-1,n)
    G = range(n)
    phi = [Q(rng.randrange(20),2) for x in G]
    t = rng.randrange(n)
    H = set(x%n for x in range(-7,8))
    C = set(x%n for x in range(-4,5))
    inner = set(x%n for x in range(-3,4))
    A = {0,1,n-1}
    p = {0:Q(1,7),1:Q(2,7),n-1:Q(4,7)}
    Z = {(x-c)%n for x in H for c in inner}
    cases = 0
    for i,a,r in product((1,half),(0,1,n-3),(2,4,8)):
        R = {x:sum(p[y]*phi[(t+i*(a+x+y))%n] for y in A) for x in G}
        M = {z:sum(R[(z+c)%n]**r for c in inner)/len(C) for z in Z}
        assert sum(M.values())*len(C) >= len(inner)*sum(R[x]**r for x in H)
        assert max(M.values()) >= sum(M.values())/len(M)
        z = max(M,key=M.get)
        l = [phi[(t+i*(a+z+c))%n] for c in G]
        b0 = Q(1,113)
        b = b0+sum(l[c] for c in C)/len(C)
        f = [(b0+l[c])/b if c in C else Q(0) for c in G]
        assert sum(f) == len(C)
        I = sum(sum(p[y]*f[(x+y)%n] for y in A)**r for x in G)/len(C)
        assert I*b**r >= M[z]
        J = {0,1,n-1,3,n-3}
        assert max(sum(phi[(c+i*y)%n] for y in J) for c in G) >= (
            b*max(sum(f[(c+y)%n] for y in J) for c in G)-len(J)*b0)
        cases += 1
    return cases


if __name__ == '__main__':
    print(json.dumps(dict(status="passed", product_estimates=estimates(),
                          normalized_transfers=modular(23)+modular(25)),indent=2))

