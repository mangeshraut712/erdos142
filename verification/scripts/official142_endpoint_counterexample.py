#!/usr/bin/env python3
"""Exact checks for the numerical endpoint example in (D140)--(D147).

For a finite list of queries we compute the actual covering infimum.
The proof of the asymptotic assertions is analytic.
"""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import ceil, floor
import json


def parameters():
    lower = F("1.4142")
    upper = F("1.42")
    maximum = F(1, 3_000_000)
    assert lower**2 < 2 < upper**2
    assert 2 - lower + F(1, 100_000) < min(1 / upper, 2 / upper**2)
    assert 2 - lower - F(1, 2) + F(1, 100_000) < upper**-7
    assert upper * maximum < F(1, 100_000)
    sums = [sum(F(100, 101)**i for i in range(1, h+1)) for h in range(9)]
    assert (2 - upper) * sums[3] > upper
    assert sums[2] / 2 + (F(3, 2) - upper) * sums[8] > upper
    assert 101 / (1 - maximum) <= 102
    assert upper / ((lower-1) * (lower*(1-maximum)-1)) < 9


def check_model(k, a, counts):
    d = (k-1).bit_length()
    M = max(10**6*k, ceil(100/(a*a-2)))
    X = M*M
    sigma = F(101, 100)
    kappa = F(1, M)
    assert a*a*(1-kappa)**2 > 2
    assert a*(1-kappa) > 1
    assert 80*kappa < F(1, k)
    top = 22
    x = [X*a**j for j in range(top+1)]
    w = [F(1)]
    eps = []
    for j in range(top):
        power = next(h**d for h in range(j+2) if h**d >= j)
        eps.append(kappa * sigma**(j-power))
        if j:
            assert eps[j] <= sigma*eps[j-1]
        w.append(w[-1]*(1-eps[j]))
    cost = [s*r for s, r in zip(x, w)]
    assert all(a < b for a, b in zip(cost, cost[1:]))

    @lru_cache(None)
    def cover(t, j):
        """Minimize over all indices up to j and arbitrary unit-rate fill."""
        counts["subproblems"] += 1
        if t <= 0:
            return F(0)
        while j and cost[j] > t:
            j -= 1
        if not j:
            return F(t)
        best = F(t)
        # Larger multiplicities cannot improve the first complete cover.
        for copies in range(ceil(t/x[j]), -1, -1):
            counts["branches"] += 1
            rest = max(0, t - copies*x[j])
            price = copies*cost[j]
            if price + rest*w[j-1] >= best:
                continue
            best = min(best, price + cover(rest, j-1))
        return best

    def f(t):
        # All omitted larger indices cost more than the unit-rate cover.
        assert 0 <= t < cost[top]
        counts["cover_queries"] += 1
        return cover(t, top)

    def R(n):
        return ceil(f(n))

    for j in range(8, 14):
        assert f(x[j]) == cost[j]
        assert f(2*x[j]) == 2*cost[j]
        counts["exact_doublings"] += 1
        m = ceil(x[j])
        assert 2*cost[j] <= R(2*m) <= 2*R(m) <= 2*cost[j]+4
        n = floor(x[j+1]/2)
        assert R(n) >= n*w[j]
        assert R(2*n) <= cost[j+1]+1
        if eps[j] == kappa:
            assert R(2*n) <= (1-kappa/2)*2*R(n)
            counts["strict_losses"] += 1
        for i in range(j):
            y = floor(x[i])
            z = m - y
            assert R(m) <= R(y) + R(z)
            assert R(m) + R(y) <= R(m+y+ceil(F(m+y, k-1)))
            assert R(y)*k <= R(2*k*y)
            counts["splitting_packing_product_triples"] += 1
        for h in (0, 1, 2, 3):
            assert R(m+h+1)-R(m+h) in (0, 1)
            counts["integer_increments"] += 1
    counts["models"] += 1


def main():
    parameters()
    counts = Counter()
    for k in (3, 4, 5):
        for a in (F(71, 50), F(14143, 10000)):
            check_model(k, a, counts)
    assert counts["strict_losses"] > 0
    print(json.dumps({"status": "ok", **counts}, sort_keys=True))


if __name__ == "__main__":
    main()
