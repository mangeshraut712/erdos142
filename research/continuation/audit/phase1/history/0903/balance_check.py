#!/usr/bin/env python3
"""Checks of the self-transport identity and balanced posterior experiments.

The exact enumeration uses rational arithmetic. Last-stage numerical
examples use decimal arithmetic only as diagnostics and are labeled as such.
No external packages are required.
"""
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from itertools import product
from math import prod
from random import Random
import json


def exact_constants():
    t = Q(1, 4000)
    assert 2*t/1000 - 2*t*t - 4*t**3 > Q(3, 10**7)
    assert (1+t)/(1-t)**2 < Q(10, 9)
    assert 2**7 > 100
    assert (Q(16, 1000)+Q(8, 100))/56+Q(1, 150) < Q(1, 100)
    assert Q(99,100)**2*96 > (8+Q(5,3))**2
    assert 9900+71*Q(5,3)-3240*Q(1,500) > 10011
    count = 0
    for i, j in product(range(29), repeat=2):
        x, y = Q(i, 7), Q(j, 8)
        a = max(0, 1-y)
        assert (9+x)**2*(9+y)**2 - (8100+1800*x+71*x*x+1620*(y-1)-3240*a*a) == (
            x*x*y*(18+y) + (81+18*x)*(y-1)**2 + 10*(x-18*a)**2 + 360*x*(a-(1-y)))
        count += 1
    return count


def posterior(f, weights, g, q):
    # Z is max-normalized by a positive factor after adding the anchor.
    # Start from arbitrary positive scales to generate nonuniform marginals
    # for which the balancing equations are exact.
    n, d = len(f), len(f[0])
    I, X = range(n), range(d+1)
    scores = [[1]+[Q(x, 5) for x in row] for row in f]
    law = [Q(x, sum(weights)) for x in weights]
    K = {(i,j): sum(law[x]*scores[i][x]*scores[j][x] for x in X) for i in I for j in I}
    J = {(i,j): g[i]*g[j]*K[i,j]**q for i in I for j in I}
    total = sum(J.values())
    J = {key: x/total for key, x in J.items()}
    p = [sum(J[i,j] for j in I) for i in I]
    # alpha_i = (g_i/p_i) / sqrt(total). Its scale cancels in the posterior.
    alpha = [Q(g[i], 1)/p[i] for i in I]
    recovered = {(i,j): Q(0) for i in I for j in I}
    mean = [Q(0) for i in I]
    used = 0
    for word in product(X, repeat=q):
        mass = prod(law[x] for x in word)
        v = [p[i]*alpha[i]*prod(scores[i][x] for x in word) for i in I]
        if not sum(v):
            continue
        u = sum(v)
        pw = [s/u for s in v]
        pi = mass*u*u/total
        used += 1
        for i in I:
            mean[i] += pi*pw[i]
            for j in I:
                recovered[i,j] += pi*pw[i]*pw[j]
    assert recovered == J and mean == p
    return used


def solve_balancing(Z, p, q):
    # Symmetric geometric averaging, tested by row-sum residual.
    I = range(len(p))
    M = [[Z[i][j]**q for j in I] for i in I]
    alpha = [1/M[i][i].sqrt() for i in I]
    for _ in range(500):
        w = [alpha[i]*sum(M[i][j]*alpha[j]*p[j] for j in I) for i in I]
        if max(abs(a-1) for a in w) < D('1e-50'):
            break
        alpha = [a / b.sqrt() for a,b in zip(alpha,w)]
    else:
        raise AssertionError("balancing did not converge")
    J = [[p[i]*p[j]*alpha[i]*alpha[j]*M[i][j] for j in I] for i in I]
    err = max(abs(sum(J[i])-p[i]) for i in I)
    assert err < D('1e-49')
    KL = sum(J[i][j]*(J[i][j]/(p[i]*p[j])).ln() for i in I for j in I)
    logB = -2*sum(p[i]*alpha[i].ln() for i in I)/q
    logZ = sum(J[i][j]*Z[i][j].ln() for i in I for j in I)
    assert abs(logZ-logB-KL/q) < D('1e-48')
    EZ = sum(J[i][j]*Z[i][j] for i in I for j in I)
    assert EZ + D('1e-48') >= logB.exp()
    return alpha, logB.exp(), EZ, err


def balanced_model(rng, n, m):
    # Uniform diagonal edge coupling. Every site has a different random
    # partition into halves, so all edge products vanish although individual
    # row means and their projections can vary.
    I, X = range(n), range(m)
    f = [[D(0) for x in X] for i in I]
    for x in X:
        for i in rng.sample(I, n//2):
            f[i][x] = D(2)
    g = [[2-f[i][x] for x in X] for i in I]
    p = [D(1)/n for i in I]
    raw = [rng.randrange(1, 23) for x in X]
    mu = [D(v)/sum(raw) for v in raw]
    d = [sum(f[i][x]*mu[x] for x in X) for i in I]
    e = [sum(g[i][x]*mu[x] for x in X) for i in I]

    def inner(a,b):
        return sum(mu[x]*a[x]*b[x] for x in X)

    assert all(inner(f[i], g[i]) == 0 and abs(d[i]+e[i]-2)<D('1e-65') for i in I)
    Z = [[8+inner(f[i], f[j]) for j in I] for i in I]
    ZZ = [[8+inner(g[i], g[j]) for j in I] for i in I]
    q = 600
    a, B, EZ, err = solve_balancing(Z, p, q)
    b, BB, EZZ, err2 = solve_balancing(ZZ, p, q)
    root = D(96).sqrt()
    T = [[(64+16*(d[i]+e[j])-8*inner(f[i],g[j]))/root for j in I] for i in I]
    mixed = sum(p[i]*p[j]*a[i]*b[j]*T[i][j]**q for i in I for j in I)
    assert mixed <= 1+D('1e-47')
    assert max(B,BB) + D('1e-46') >= root*(-D(n).ln()/q).exp()
    assert max(EZ,EZZ) > D(8)+D(5)/3
    return max(err,err2), max(EZ, EZZ)-8


def main():
    rng = Random(124777)
    exact = exact_constants()
    words = cases = 0
    for n, d in [(2, 1), (2, 2), (3, 2), (4, 3)]:
        for _ in range(3):
            f = [[rng.randrange(6) for x in range(d)] for i in range(n)]
            weights = [rng.randrange(1,8) for x in range(d+1)]
            g = [rng.randrange(1,15) for i in range(n)]
            for q in (1,2,3,4):
                words += posterior(f, weights, g, q)
                cases += 1
    with localcontext() as ctx:
        ctx.prec = 72
        runs = [balanced_model(rng, n, m) for n,m in product((2,4,6,8),(1,3,11,20))]
    print(json.dumps(dict(status="passed", exact_scalar_comparisons=exact,
                          exact_prescribed_marginals=cases, exact_biased_words=words,
                          decimal_diagnostics=len(runs), order=600, precision=72,
                          max_marginal_error=str(max(err for err,b in runs)),
                          min_larger_self_mean=str(min(b for err,b in runs))), indent=2))


if __name__ == '__main__':
    main()
