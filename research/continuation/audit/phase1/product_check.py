#!/usr/bin/env python3
"""Exact arithmetic for PRODUCTS.tex. The finite checks verify components."""
from fractions import Fraction as Q
from itertools import combinations,product
from math import prod
from random import Random
import json


def mean(xs):
    a = list(xs)
    return sum(a,Q(0))/len(a)


def constants():
    # log(.999) >= -1/999 > -.0011
    assert Q(1,999) < Q(11,10000)
    assert Q(377,10000)*Q(9999,10000)-Q(1,10**12) > Q(37,1000)
    assert Q(37,1000)-Q(1,10**12)-Q(11,10000) >= Q(35,1000)
    assert Q(2,1000)-Q(995,1000)*Q(4,100) == -Q(378,10000)
    for m in range(1,100):
        # exp(1)>2.
        assert m*(m-1)*1000 <= 2**(9*m+1)


def collars(n,m):
    rng = Random(1130+n)
    f = [Q(rng.randrange(14),5) for x in range(n)]
    rows = range(m)
    laws = [[Q(rng.randrange(4),2) for x in range(n)] for _ in rows]
    for law in laws:
        law[0] += 1
        s = sum(law)
        law[:] = [w/s for w in law]
    radii = [rng.randint(1,3) for _ in rows]
    X = {}
    V = {}
    for t in range(m+1):
        for i in rows:
            r = radii[i]+t
            parts = [sum(laws[i][z]*f[(x-z)%n] for z in range(n)) for x in range(n)]
            X[i,t] = [mean(parts[(x-h)%n] for h in range(-r,r+1)) for x in range(n)]
            V[i,t] = 2*r+1
            if t:
                for y in (-1,0,1):
                    assert all(V[i,t-1]*X[i,t-1][x] <= V[i,t]*X[i,t][(x+y)%n]
                               for x in range(n))
    cases = 0
    for k in range(1,m+1):
        for S in combinations(rows,k):
            B,j = S[:-1],S[-1]
            for t in range(m):
                R = prod(Q(V[i,t+1],V[i,t]) for i in B)
                s = mean(prod(X[i,t][x] for i in S) for x in range(n))
                h = [Q(1,11),Q(3,11),Q(7,11)]
                weight = [(i-1,h[i]) for i in range(3)]
                y = mean(prod(X[i,t+1][x] for i in B) *
                         sum(w*X[j,t][(x-b)%n] for b,w in weight)
                         for x in range(n))
                assert s <= R*y
                sf = mean(f[x]*prod(X[i,t][x] for i in S) for x in range(n))
                yf = mean(prod(X[i,t+1][x] for i in S) *
                          sum(w*f[(x-b)%n] for b,w in weight) for x in range(n))
                assert sf <= R*Q(V[j,t+1],V[j,t])*yf
                cases += 1
    return cases


def coordinates(n):
    # Product group with independent ternary coordinates and common density f.
    G = list(product(range(3),repeat=n))
    rng = Random(1441+n)
    base = []
    for i in range(n):
        r = rng.randint(1,8)
        base.append((Q(3*r,r+1),Q(3,r+1),Q(0)))
    f = {x:prod(base[i][x[i]] for i in range(n)) for x in G}
    assert mean(f.values()) == 1
    X = []
    for i in range(n):
        b = mean(u*u for u in base[i])
        Zi = {x:base[i][x[i]]/b for x in G}
        assert mean(Zi[x]*f[x] for x in G) == 1
        assert mean(Zi.values()) == 1/b <= Q(2,3)
        X.append(Zi)
    cases = 0
    for k in range(1,n+1):
        for S in combinations(range(n),k):
            g = {x:prod(X[i][x] for i in S) for x in G}
            assert mean(g[x]*f[x] for x in G) == 1
            assert mean(g.values()) <= Q(2,3)**k
            # Convolution by the entire annihilator fixes the tested coordinates.
            W = [x for x in G if all(x[i] == 0 for i in S)]
            for i in range(n):
                if i not in S:
                    assert all(mean(X[i][x] for x in G if x[i] == y) == X[i][tuple([y]*n)]
                               for y in range(3))
                    assert mean(X[i][x] for x in W) == mean(X[i].values())
            assert mean(f[x] for x in W) >= Q(3,2)**k
            cases += 1
    return cases


def extraction(n):
    rng = Random(5522+n)
    X = [[Q(rng.randrange(5),3) for _ in range(9)] for _ in range(n)]
    p = [Q(rng.randrange(1,5)) for _ in range(9)]
    p = [a/sum(p) for a in p]
    m = 3
    E = [sum(a*b for a,b in zip(row,p)) for row in X]
    X = [[v/w for v in row] for w,row in zip(E,X)]
    Ebar = sum(p[x]*mean(row[x] for row in X)**m for x in range(9))
    assert Ebar >= 1
    rep = good = Q(0)
    for S in product(range(n),repeat=m):
        val = sum(p[x]*prod(X[i][x] for i in S) for x in range(9))
        if len(set(S)) != m:
            rep += val/n**m
        else:
            good += val/n**m
    assert Ebar == rep + good
    assert rep <= Q(m*(m-1),2*n)*max(max(row) for row in X)**m
    return n**m


if __name__ == '__main__':
    constants()
    print(json.dumps(dict(status="passed",collar_comparisons=collars(23,4)+collars(25,5),
                          independent_families=coordinates(3)+coordinates(5),
                          extraction_words=sum(extraction(i) for i in (5,7,11))),indent=2))

