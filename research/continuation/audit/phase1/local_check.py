#!/usr/bin/env python3
"""Exact local identities including non-symmetric row masks and both orientations.
Artificial small tests check the algebra. No large-host inference is made.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random
import json


def mean(data):
    xs = list(data)
    return sum(xs, Q(0)) / len(xs)


def comparisons():
    t, d = Q(1,10**7), Q(1,10**36)
    # exp(-x) <= 2^(-x) for x>0, n >= 10^4 and L >= 2.
    assert (1+d)**2 + 3*Q(1,2**200) <= 1+4*d
    assert 3*t*t/4 > d + Q(4,10**18)
    assert 10*d < Q(4,10**18)**2
    assert 1-d-4*d/t >= 1-t
    assert 1-t-t*(1+d)/(1-t) >= 1-4*t
    assert (1-t)/(1+d) >= 1-2*t
    assert (1+d)/(1-2*t)**2 <= 1+Q(1,10**5)
    assert ((1+d)*Q(1,1000)+2*t)/(1-t) <= Q(3,1000)
    assert (Q(3,1000)+10*t)/(1-10*t) < Q(4,1000)
    assert Q(1,2**20)+Q(4,1000)/(1-Q(1,8)) < Q(1,100)
    assert (1-t)*(1-10*t) >= Q(999,1000)


def ap(n):
    half = pow(2, -1, n)
    cases = 0
    for t, x, y, z in product(range(n), repeat=4):
        a = (t+x+y) % n
        b = (t+(x+z)*half) % n
        c = (t+z-y) % n
        assert (a-2*b+c) % n == 0
        assert (a == b == c) == ((x-z+2*y) % n == 0)
        cases += 1
    return cases


def bayes(n):
    A = range(-3,4)
    W = range(-1,2)
    rng = Random(128*n)
    val = [Q(rng.randrange(13),3) for _ in range(n)]
    cases = 0
    for r in range(4,8):
        for Y in combinations(A,r):
            obs = {}
            for y,u in product(Y,W):
                obs.setdefault((y+u)%n,[]).append(u)
            probabilities = {a:Q(len(U),len(Y)*len(W)) for a,U in obs.items()}
            for a,U in obs.items():
                assert Q(len(W),len(U)) == 1/(len(Y)*probabilities[a])
            assert sum(probabilities.values()) == 1
            for z in A:
                f = mean(val[(z-y)%n] for y in Y)
                g = {a:mean(val[(z-a+u)%n] for u in U) for a,U in obs.items()}
                assert sum(probabilities[a]*g[a] for a in obs) == f
                assert f*f <= sum(probabilities[a]*g[a]**2 for a in obs)
                cases += 1
    return cases


def local(n):
    # All index sets are symmetric except for the retained subsets and Omega.
    W, V, V1, V2 = range(-1,2), range(-3,4), range(-5,6), range(-6,7)
    Y, Z, Om = (-3,-1,1,2), (-2,-1,0,2,3), (-2,-1,1,3)
    B = set(x+u-v for x,u,v in product(Om,W,W))
    rng = Random(774+n)
    phi = [Q(rng.randint(1,23),10) for _ in range(n)]
    t = rng.randint(1,n-1)
    half = pow(2,-1,n)
    cases = 0
    for rev in (False,True):
        rows, opp = (Z,Y) if rev else (Y,Z)
        c = 1 if rev else half
        for y in rows:
            def a(z):
                return phi[(t+(y-z if rev else z-y))%n] if z in opp else Q(0)
            def f(x):
                return phi[(t+c*x)%n]
            d = mean(a(z) for z in V)
            H = {x:mean(a(z)*f(x+z) for z in V)/d for x in range(n)}
            covers = {(u,v):{} for u,v in product(W,W)}
            for x0 in B:
                def b(w):
                    return f(x0+w) if w in V1 else Q(0)
                m1 = mean(a(w) for w in V2)
                m2 = mean(b(w) for w in V2)
                assert m1 == d*len(V)/len(V2)
                for u,v in product(W,W):
                    A = [a(w-u)/m1 for w in V2]
                    C = [b(w-v)/m2 for w in V2]
                    assert mean(A) == mean(C) == 1
                    x = (x0+u-v)%n
                    assert mean(r*s for r,s in zip(A,C)) == H[x]/m2
                    assert mean((r-1)*(s-1) for r,s in zip(A,C)) == H[x]/m2-1
                    covers[u,v][x] = (H[x]-1)**4
                    cases += 1
            assert all(set(x%n for x in Om) <= set(R) for R in covers.values())
            assert sum((H[x%n]-1)**4 for x in Om) <= mean(sum(R.values()) for R in covers.values())
    return cases


def deletion():
    # Check accounting for every deletion trajectory of a nonnegative binary
    # 3 by 3 matrix at threshold 2/3. This checks the path identity only.
    visited = 0
    for data in product(range(2),repeat=9):
        seen = set()
        def search(r,c,lost):
            nonlocal visited
            if (r,c) in seen:
                return
            seen.add((r,c))
            visited += 1
            assert sum(data[3*i+j] for i in r for j in c)+lost == sum(data)
            assert lost <= (6-len(r)-len(c))*2
            for i in r:
                s = sum(data[3*i+j] for j in c)
                if s < 2:
                    search(r-{i},c,lost+s)
            for j in c:
                s = sum(data[3*i+j] for i in r)
                if s < 2:
                    search(r,c-{j},lost+s)
        search(frozenset(range(3)),frozenset(range(3)),0)
    return visited


if __name__ == '__main__':
    comparisons()
    print(json.dumps(dict(status='passed',ap_identities=sum(ap(n) for n in (3,5,7,9)),
                          bayes=bayes(19), conditional_pairs=local(19)+local(21),
                          deletion_states=deletion()),indent=2))

