#!/usr/bin/env python3
"""Independent rational checks of the edge-mixture identities.

Run with python3 mixture_check.py. No external dependencies.
"""
from fractions import Fraction as Q
from itertools import product
from math import prod
from random import Random
import json


def check(coupling, f, g, sites, q):
    rows, columns = range(len(f)), range(len(g))
    supported = set(coupling)
    total = sum(coupling.values())
    R = {(y, z): Q(coupling.get((y, z), 0), total)
         for y in rows for z in columns}
    P = [sum(R[y, z] for z in columns) for y in rows]
    C = [sum(R[y, z] for y in rows) for z in columns]
    D = max(R[y, z] / (P[y] * C[z]) for y in rows for z in columns)
    T = range(len(sites))
    mu0 = [Q(m, sum(sites)) for m in sites]

    def bary(p, v):
        return [sum(p[i] * v[i][x] for i in range(len(p))) for x in T]
    F, G = bary(P, f), bary(C, g)
    A = sum(mu0[x] * F[x]**2 * G[x]**2 for x in T)
    if not A:
        return 0, 0, 0
    mu = [mu0[x] * F[x]**2 * G[x]**2/A for x in T]
    K = {(y, k): sum(mu0[x] * G[x]**2 * f[y][x] * f[k][x] for x in T)/A
         for y in rows for k in rows}

    def moment(u, exponent):
        return sum(u[y] * u[k] * K[y, k]**exponent for y in rows for k in rows)
    M = moment(P, q)
    base = sum(mu0[x] * G[x]**2 for x in T)
    # The factor exp(-q L) cancels from the bias. Work directly with raw f.
    U = {}
    for x in T:
        if not mu[x]:
            continue
        U[x] = [sum(R[y, z] * g[z][x]/G[x] for z in columns) for y in rows]
        assert sum(U[x]) == 1
        assert all(U[x][y] <= D * P[y] for y in rows)

    posterior_mean = [Q(0) for _ in rows]
    second_pair = {(y, k): Q(0) for y in rows for k in rows}
    second_column = [Q(0) for _ in T]
    mass = xmean = ymean = x2 = y2 = ratio = Q(0)
    used = skipped = 0
    for W in product(T, repeat=q):
        pi = prod(mu0[x] * G[x]**2 / base for x in W)
        weight = [prod(f[y][x] for x in W) for y in rows]
        u = sum(P[y] * weight[y] for y in rows)
        if not pi * u:
            skipped += 1
            continue
        used += 1
        bias = pi * u**2 / (M * (A/base)**q)
        mass += bias
        PW = [P[y] * weight[y]/u for y in rows]
        RW = {(y, z): PW[y] * R[y, z]/P[y] for y in rows for z in columns}
        CW = [sum(RW[y, z] for y in rows) for z in columns]
        for y in rows:
            posterior_mean[y] += bias * PW[y]
            for k in rows:
                second_pair[y, k] += bias * PW[y] * PW[k]
        FW, GW = bary(PW, f), bary(CW, g)
        mixed = {(y, z): (9*R[y, z] + RW[y, z])/10 for y in rows for z in columns}
        assert all(not mixed[key] for key in set(R) - supported)
        p1 = [sum(mixed[y, z] for z in columns) for y in rows]
        c1 = [sum(mixed[y, z] for y in rows) for z in columns]
        assert all(c1[z] <= D*C[z] for z in columns)
        assert all(9*mixed[y, z] <= 10*D*p1[y]*c1[z] for y in rows for z in columns)
        FF, GG = bary(p1, f), bary(c1, g)
        ratio += bias * sum(mu0[x] * FF[x]**2 * GG[x]**2 for x in T)/A
        for x in T:
            if not mu[x]:
                continue
            X, Y = FW[x]/F[x], GW[x]/G[x]
            assert Y == sum(U[x][y] * PW[y]/P[y] for y in rows)
            second_column[x] += bias * Y**2
            m = bias * mu[x]
            xmean += m*X
            ymean += m*Y
            x2 += m*X**2
            y2 += m*Y**2
            assert (9+X)**2*(9+Y)**2 == (
                8100 + 1800*X + 80*X**2 + 1620*(Y-1) - 32400*(Y-1)**2
                + X**2*Y*(18+Y) + (81+18*X)*(Y-1)**2 + (X+180*(Y-1))**2)
    assert mass == 1
    for y in rows:
        assert posterior_mean[y] == P[y]*sum(P[k]*K[y, k]**q for k in rows)/M
        for k in rows:
            assert second_pair[y, k] == P[y]*P[k]*K[y, k]**q/M
    assert x2 == moment(P, q+1)/M and x2**q >= M
    for x in U:
        assert second_column[x] == moment(U[x], q)/M
    assert y2 == sum(mu[x]*moment(U[x], q)/M for x in U)
    assert 10000*ratio >= -25920 + 1800*xmean + 80*x2 + 66420*ymean - 32400*y2
    return 1, used, skipped


def directed():
    # Explicit lower and upper numerical estimates by geometric series.
    assert -25920 + (1800+66420)*Q(99999, 100000) + 80*Q(5, 3) - 32400*Q(40001, 40000) >= 10031
    assert 1 / (1-Q(44, 2*10**6)) <= Q(40001, 40000)
    assert Q(22, 4*10**6) <= Q(1, 10**5)
    assert Q(1, 2**15) < Q(1, 10**4)
    assert 2/(1+Q(35, 400))**2 > Q(5, 3)
    assert 1+Q(3,10)+Q(9,200)+Q(27,6000)/(1-Q(3,40)) < Q(135,100)

    # Uniform off-diagonal coupling with f_i=g_i=n times the i-th atom.
    # K(i,j)=n*1_{i=j}. Biased samples are the constant words.
    n, L = 40001, 11
    q = 20*L
    assert Q(27, 10)**L >= n
    assert n**(q-1) >= Q(5, 3)**q
    assert Q(n, n-1) == Q(40001, 40000)
    mixture = ((9+n)**2 * 9**2 + (n-1) * 9**2 * (9+Q(n,n-1))**2)/(10000*n)
    assert mixture > Q(1003,1000)
    # At n=2 these same kernels exhibit the exact two-point obstruction.
    assert Q(2, 2-1) > Q(40001,40000)
    for j in range(101):
        p = Q(j, 100)
        assert 4*p*(1-p) <= 1
    return str(mixture)


def main():
    rng = Random(114209)
    cases = used = skipped = 0
    for n, m, k in [(2, 2, 2), (2, 3, 2), (3, 2, 3), (3, 3, 3)]:
        for _ in range(14):
            r = {(i, j): rng.randrange(1, 6) for i in range(n) for j in range(m)
                 if i == j % n or j == i % m or rng.randrange(3)}
            f = [[rng.randrange(4) for x in range(k)] for i in range(n)]
            g = [[rng.randrange(4) for x in range(k)] for j in range(m)]
            sites = [rng.randrange(1, 8) for x in range(k)]
            for q in (1, 2, 3, 4):
                a, b, c = check(r, f, g, sites, q)
                cases += a
                used += b
                skipped += c
    assert cases >= 200 and used > 3000 and skipped > 0
    print(json.dumps(dict(cases=cases, nonzero_words=used, zero_words=skipped,
                          directed_mixture=directed(), status="passed"), indent=2))


if __name__ == "__main__":
    main()
