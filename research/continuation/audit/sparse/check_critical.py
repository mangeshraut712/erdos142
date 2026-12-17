#!/usr/bin/env python3
"""Rational and integer tests for the critical three-term variational transfer."""

import json
from fractions import Fraction as F
from itertools import product
from math import factorial, lcm


def rank_nullspace(rows, n):
    A = [[F(x) for x in row] for row in rows]
    pivots = []
    for col in range(n):
        ix = next((i for i in range(len(pivots), len(A)) if A[i][col]), None)
        if ix is None:
            continue
        j = len(pivots)
        A[ix], A[j] = A[j], A[ix]
        denom = A[j][col]
        A[j] = [a / denom for a in A[j]]
        for i, row in enumerate(A):
            if i != j and row[col]:
                A[i] = [v-row[col]*w for v, w in zip(row, A[j])]
        pivots.append(col)
    basis = []
    for col in range(n):
        if col in pivots:
            continue
        v = [F(0)] * n
        v[col] = F(1)
        for i, j in enumerate(pivots):
            v[j] = -A[i][col]
        d = lcm(*(x.denominator for x in v))
        basis.append([int(x*d) for x in v])
    return basis


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def certificate(P, r, D):
    size = len(r)
    maxdet = factorial(size) * (3*D)**size
    assert P > maxdet
    patterns = list(product(range(-3*D, 3*D+1), repeat=size))
    relations = [w for w in patterns if dot(r, w) % P == 0]
    basis = rank_nullspace(relations, size)
    assert basis
    assert all(abs(y) <= maxdet for u in basis for y in u)
    # Enumerate coefficient vectors on progressively larger cubes.
    for bound in range(1, len(patterns)+1):
        for coeff in product(range(1, bound+1), repeat=len(basis)):
            if max(coeff) != bound:
                continue
            v = [dot(row, coeff) for row in zip(*basis)]
            if not all(v):
                continue
            if all((dot(r, w) % P == 0) == (dot(v, w) == 0) for w in patterns):
                if v[0] < 0:
                    v = [-y for y in v]
                assert max(map(abs, v)) <= size * maxdet * len(patterns)
                return v, len(patterns)
    raise AssertionError("no integer lift")


def lift_checks():
    count = 0
    checked = 0
    largest = 0
    parity = {0, 1}
    for P, D, sample in [(167, 1, [1, 2, 5, 19, 51, 84, 112, 163, 166]),
                          (1301, 2, [1, 2, 31, 651, 867, 1299])]:
        assert all(P % i for i in range(2, int(P**0.5)+1))
        for s, t in product(sample, repeat=2):
            v, tests = certificate(P, (1, s, t), D)
            count += 1
            checked += tests
            largest = max(largest, max(map(abs, v)))
            parity.discard(v[0] % 2)
    assert not parity
    return dict(lifts=count, frequency_relations=checked, largest_frequency=largest)


def area(X, Y, Z):
    """Exact area for x in X, y in Y, 2y-x in Z."""
    a, b = X
    c, d = Y
    def antiderivative(z):
        k = lambda u: max(F(0), u)**2
        return (k(z+b-2*c)-k(z+a-2*c)-k(z+b-2*d)+k(z+a-2*d))/4
    return antiderivative(Z[1])-antiderivative(Z[0])


def profile_checks():
    cells = [(F(i, 2), F(i+1, 2)) for i in range(2)]
    assert area((F(0), F(1)), (F(0), F(1)), (F(0), F(1))) == F(1, 2)
    checks = 0
    for q in range(1, 6):
        for alpha in [F(1, 7), F(1, 3), F(4, 9)]:
            def lift(row, interval):
                return tuple((row+alpha*x)/q for x in interval)
            for i, j, k in product(range(q), repeat=3):
                for X, Y, Z in product(cells, repeat=3):
                    a = lift(i, X)
                    b = lift(j, Y)
                    c = lift(k, Z)
                    measured = sum(area(a, b, tuple(z+r for z in c)) for r in (-1, 0, 1))
                    expected = (alpha/q)**2 * area(X, Y, Z) if (2*j-i-k) % q == 0 else 0
                    assert measured == expected, (q, alpha, i, j, k, X, Y, Z)
                    checks += 1
    return checks


def finite_checks():
    tests = 0
    for n in range(1, 11):
        P = next(x for x in range(3*n+1, 30*n)
                 if all(x % j for j in range(2, int(x**0.5)+1)))
        for bits in range(1 << n):
            A = {x+1 for x in range(n) if bits >> x & 1}
            modular = sum((2*y-x) % P in A for x, y in product(A, repeat=2))
            direct = sum(x != y and 2*y-x in A for x, y in product(A, repeat=2))
            ascending = sum(x < y < 2*y-x and 2*y-x in A for x, y in product(A, repeat=2))
            assert modular == direct + len(A) and direct == 2*ascending
            tests += 1
    return tests


if __name__ == "__main__":
    print(json.dumps({"lifts": lift_checks(), "profile_areas": profile_checks(),
                      "finite_extended_sets": finite_checks()}, indent=2, sort_keys=True))
