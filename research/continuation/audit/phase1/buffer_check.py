#!/usr/bin/env python3
"""Exact checks for BUFFER_OBSTRUCTION.tex. Small fields test the conditional
projection identities and elementary cyclic groups test digit couplings.
No finite run is substituted for the asymptotic existence argument.
"""
from fractions import Fraction as Q
from itertools import product,combinations
from collections import Counter
import json


def field_kernel(q,u):
    return [(a,b) for a,b in product(range(q),repeat=2) if (u[0]*a+u[1]*b)%q == 0]


def linear():
    count = 0
    for q in (3,5,7):
        dirs = [(1,t) for t in range(q)] + [(0,1)]
        for u in dirs:
            A = field_kernel(q,u)
            assert len(A) == q
            for v in dirs:
                B = field_kernel(q,v)
                c = Counter(((x+a)%q,(y+b)%q) for x,y in A for a,b in B)
                if u == v:
                    assert set(c) == set(A) and set(c.values()) == {q}
                else:
                    assert len(c) == q*q and set(c.values()) == {1}
                count += 1
    return count


def tags(n,r,q):
    # Exact flags and linear coordinates under the illustrative analogue over
    # F_q^2, requiring a zero vector at the single active flag.
    trials = 0
    flag = Q(1,n)
    alpha = (1-flag)**(n-1)/q**2
    for k in range(r+1):
        law = Counter()
        uniform = Counter()
        for bits in product((0,1),repeat=n):
            prob = flag**sum(bits)*(1-flag)**(n-sum(bits))
            for zeros in product((0,1),repeat=r):
                raw = prob * Q(1,q)**sum(zeros)*(1-Q(1,q))**(r-sum(zeros))
                obs = bits[:r], zeros[:k]
                uniform[obs] += raw
                if sum(bits) != 1:
                    continue
                loc = bits.index(1)
                weight = Q(zeros[loc],q) if loc < r else Q(1,q*q)
                law[obs] += raw*weight/alpha
        assert sum(law.values()) == sum(uniform.values()) == 1
        for (flags,zeros),mass in uniform.items():
            if sum(flags)>1:
                val = Q(0)
            elif sum(flags)==0:
                val = (1-r*flag)*(1-flag)**(-r)
            else:
                idx = flags.index(1)
                val = (1-flag)**(1-r)*(q*zeros[idx] if idx < k else 1)
            assert law[flags,zeros]/mass == val
            trials += 1
    return trials


def cyclic():
    count = 0
    for b,d in ((5,3),(7,3),(11,3),(13,2)):
        m = b**d
        for x in range(m):
            for i in range(1,d+1):
                char = Q(x%b**i,b**i)
                digit = Q((x//b**(i-1))%b,b)
                assert 0 <= char-digit < Q(1,b)
                count += 1
            for y in (0,1,3,m-1):
                assert all((x+y)%b**i == ((x+y)%m)%b**i for i in range(1,d+1))
    return count


def estimates():
    checks = 0
    for m in (16,33,100,256,1000):
        for p in (2,3,5,11):
            K = m**8
            n = K**(12*p)
            r = n//K
            D = 24*p
            ell = r//K**(8*p)
            sig = Q(1,100*D*K*K)
            delta = Q(1,1000*n*K)
            assert ell == K**(4*p-1)
            assert Q(m,K)**(12*p) + Q(1,K)**(12*p) <= Q(2,K**(21*p//2))
            assert 2*3*K**(8*p)*K**p < K**(21*p//2)
            assert p*ell >= 50*m*(m+1)
            assert Q(1,2*n)+3*delta <= Q(1,n)
            assert D*K*sig/2+3*delta <= Q(1,100*K)
            assert Q(r*2*2,100*K*n) == Q(4,100*K**2)
            assert Q(9,10*K)**2 / Q(5,100*K*K) >= 10
            assert 3/sig < K**3
            assert 2*ell*K**(8*p) <= n
            assert Q(1,1)/(1-Q(2,K))+Q(2,K**5) < Q(10005,10000)
            assert (1/sig) <= m**20
            checks += 1
    return checks


if __name__ == '__main__':
    print(json.dumps(dict(status="passed",linear_fibers=linear(),tag_likelihoods=sum(
        tags(n,r,q) for n,r,q in ((3,2,5),(5,2,7),(7,4,11))),digit_couplings=cyclic(),
        parameter_checks=estimates()),indent=2))

