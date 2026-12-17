#!/usr/bin/env python3
"""Independent exact tests for the spectral and rectangular comparisons."""
from fractions import Fraction as Q
from itertools import product
from random import Random
import json

delta = Q(1,10**6)


def subsets(n):
    return [[i for i in range(n) if mask >> i & 1] for mask in range(1,2**n)]


def extracted(w):
    n,m = len(w),len(w[0])
    N = sum(map(sum,w))
    p = [Q(sum(row),N) for row in w]
    c = [Q(sum(row[j] for row in w),N) for j in range(m)]
    assert min(min(p), min(c)) > 0
    # The squared Hilbert--Schmidt norm on centered inputs bounds the
    # squared operator norm and is particularly small in these test cases.
    trace = sum((Q(w[i][j],N)-p[i]*c[j])**2/(p[i]*c[j])
                for i in range(n) for j in range(m))
    assert trace <= Q(1,25)
    count = 0
    for U,V in product(subsets(n),subsets(m)):
        mass = Q(sum(w[i][j] for i in U for j in V),N)
        a = sum(p[i] for i in U)
        b = sum(c[j] for j in V)
        assert abs(mass-a*b)**3 <= Q(3,1000)**3 * (a*b)**2
        count += 1
    return count


def all_binary():
    n = 3
    rectangles = count = 0
    for mask in range(1, 1 << (n*n)):
        w = [[(mask >> (n*i+j)) & 1 for j in range(n)] for i in range(n)]
        best = 0
        for U,V in product(subsets(n), repeat=2):
            size = len(U)*len(V)
            mass = sum(w[i][j] for i in U for j in V)
            if mass == size:
                if size > best:
                    best, A, B = size, U, V
            else:
                # The score after removing a common factor is the density
                # times (size/9)^delta. Incomplete rectangles lose at least
                # 1/9. Even a single edge has 9^(-delta) >= 1-8 delta.
                assert Q(mass,size) <= 1-Q(1,9) < 1-8*delta
        assert best
        rectangles += extracted([[w[i][j] for j in B] for i in A])
        count += 1
    return count, rectangles


def near_uniform():
    rng = Random(99142)
    count = tests = 0
    for n in range(2,5):
        ss = subsets(n)
        for trial in range(12):
            w = [[10**9 + rng.randint(-20,20) for j in range(n)] for i in range(n)]
            total = sum(map(sum,w))
            for U,V in product(ss, repeat=2):
                a = Q(len(U)*len(V), n*n)
                mass = Q(sum(w[i][j] for i in U for j in V),total)
                # exp(-delta log a) >= 1 + delta*(1-a) certifies that
                # the full rectangle is a maximizing choice.
                assert mass <= a*(1+delta*(1-a))
            tests += extracted(w)
            count += 1
    return count, tests


def bipartite_examples():
    gain = 0
    for n in range(6,22):
        # z is uniform. The row given z is uniform except at z.
        # f_i and g_i are n times a point mass on the n-site uniform space.
        # T = (n*averaging - identity)/(n-1), centered norm 1/(n-1).
        # The correlations are explicit, so no floating eigenvalues enter.
        q = Q(1,n-1)
        assert q*q <= Q(1,25)
        x = [0]+[1+q]*(n-1)
        y = [sum(x[j] for j in range(n) if j != i)*q for i in range(n)]
        assert sum(x) == sum(y) == n
        var = sum((a-1)**2 for a in x)/n
        assert var == q > Q(1,500)
        assert sum((a-1)**2 for a in y) == n*q*q*var
        ratio = Q(sum((9+a)**2*(9+b)**2 for a,b in zip(x,y)),10000*n)
        assert ratio > 1+Q(2,10**7)
        gain += 1
    return gain


if __name__ == "__main__":
    a, b = all_binary()
    c, d = near_uniform()
    print(json.dumps(dict(status="passed", binary_graphs=a, weighted_graphs=c,
                          rectangles_after_restriction=b+d, direct_gains=bipartite_examples()),
                     indent=2))
