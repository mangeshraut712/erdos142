#!/usr/bin/env python3
"""Exact checks for CHEAP_OBSTRUCTION.tex.

Analytic claims about limit orders and the probabilistic method stay
in the manuscript. All finite arithmetic uses integers or fractions.
"""
from fractions import Fraction as R
from itertools import product
from collections import Counter
from math import comb
import json


def Z(n,M,a,b):
    """Direct count for given number of equal scalars and equal full tags."""
    s = R(n-1,n)
    t = R(n-2,n)
    c = (R(M*b,n)*s**(a-1)*t**(n-a)) if b else 0
    d = R((n-a)*(n-a-1),n*n)*s**a*t**(n-a-2) if a<=n-2 else 0
    return (c+d)/s**(2*n-2)


def direct():
    checks = 0
    for n,M in ((2,2),(3,2),(3,3),(4,2)):
        H = list(product(product(range(n),range(M)),repeat=n))
        active = [x for x in H if sum(a==0 for a,b in x)==1 and (0,0) in x]
        assert R(len(active),len(H)) == R(n-1,n)**(n-1)/M
        z = Counter(tuple(((a-c)%n,(b-d)%M) for (a,b),(c,d) in zip(x,y))
                    for x in active for y in active)
        for u in H:
            a = sum(y[0]==0 for y in u)
            b = u.count((0,0))
            assert Z(n,M,a,b)==R(len(H)*z[u],len(active)**2)
            checks += 1
    return checks


def coefficients():
    checks = 0
    for n in (16,17,25,32,50,64,128):
        for M in (2,3,1000,10**12):
            for a in range(n+1):
                # Both sides affine in b.
                for b in {0,a}:
                    assert Z(n,M,a,b) <= 1+R(6,n)+R(4*M*b,n)
                    checks += 1
    return checks


def log_lower(x):
    """Rigorous lower bound via ln x = 2 atanh((x-1)/(x+1))."""
    if x > 2:
        k = x.numerator.bit_length() - x.denominator.bit_length()
        return k*log_lower(R(2))+log_lower(x/(2**k))
    t = (x-1)/(x+1)
    s = 2*sum(t**k/k for k in range(1,32,2))
    if t<0:
        s += 2*t**33/(33*(1-t*t))
    return s


def laws():
    checks = 0
    for n,M in ((3,3),(4,2),(16,3),(32,17)):
        for length in (2,3,5,8):
            for seed in range(4):
                sample = [tuple((((i+seed)*(k+2))%n,(i*i+k+seed*i)%M)
                                for k in range(n)) for i in range(length)]
                weights = Counter(sample)
                tot = len(sample)
                info = sum(R(a,tot)*log_lower(R(a*(n*M)**n,tot)) for a in weights.values())
                collisions = 0
                q = 0
                for x in sample:
                    for y in sample:
                        a = sum(u[0]==v[0] for u,v in zip(x,y))
                        b = sum(u==v for u,v in zip(x,y))
                        collisions += b
                        q += Z(n,M,a,b)
                assert R(collisions,tot*tot) <= R(1,M)+2*info
                assert q/(tot*tot) <= 1+(10+8*M*info)/n
                checks += 1
    return checks


def signs():
    checks = 0
    for d,L in product(range(1,7),(3,7,20)):
        size = 2**d
        F = [(1+R(1,L))**(d-x.bit_count())*(1-R(1,L))**x.bit_count()
            for x in range(size)]
        assert sum(F)==size
        assert sum(x*x for x in F)==size*(1+R(1,L*L))**d
        assert sum(x**3 for x in F)==size*(1+R(3,L*L))**d
        ZF = [sum(F[x]*F[x^t] for x in range(size))/size for t in range(size)]
        for q in (2,7,19,30):
            target = (((1+R(1,L*L))**q+(1-R(1,L*L))**q)/2)**d
            assert sum(x**q for x in ZF)/size == target
            checks += 1
        W = [min(x,R(3,2)) for x in F]
        G = [R(3,2) if (x*x+4*x)%13<6 else R(0) for x in range(size)]
        A = [R(x+1) for x in range(size)]
        E = [g-w for g,w in zip(G,W)]
        maxfour = max(abs(sum(z*(-1)**((x&t).bit_count())
                              for x,z in enumerate(E))/size) for t in range(size))
        conv = lambda a,b: [sum(a[x]*b[x^t] for x in range(size))/size for t in range(size)]
        sq = lambda f: sum(x*x for x in f)/size
        assert sq(conv(E,A)) <= maxfour**2 * sq(A)
        assert sq([a-b for a,b in zip(conv(G,G),conv(W,W))]) <= 2*maxfour**2*(sq(G)+sq(W))
    return checks


def cases():
    checks = 0
    # m=10^u. Bounds log(10)<3 and log(10)>2 suffice.
    for u in (15,20,30,50,100):
        m = 10**u
        K = m**12
        n = K**4
        Q = 100*K
        r = n//K
        L = m**19
        H = 10**8*L**2
        J = H//(10**(19*u//5))
        q = 1000*L
        t = 10*r//K
        assert t > 2*(40*m*36*u+2)
        assert J*Q*10**6 < n
        assert 10**5*m*t*(60*u+2)*3 < J
        assert 10**5*r*(60*u+2)*3 < H
        assert 10**5*q*(4+36*u+6)<J
        assert 4*10**5 * J < L**2
        assert L**4 > 8*L*10**5*J
        d0 = L**3//1000
        term = R(comb(q,2),L**4)
        tail = 2*R(q,L**2)**4
        assert R(d0,q)*term/(1+term)>R(49,100)
        assert R(d0,q)*(term+tail)<R(51,100)
        assert 2*n+d0+1 < L**10
        checks += 1
    return checks


if __name__ == '__main__':
    print(json.dumps(dict(status="passed",full_difference_counts=direct(),
        coefficient_bounds=coefficients(),law_cases=laws(),
        sign_tests=signs(),parameter_tests=cases()),indent=2))

