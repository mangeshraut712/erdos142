#!/usr/bin/env python3
"""Exact checks for the two-block bounds and the finite product comparison."""

import json
from fractions import Fraction as F
from itertools import combinations


def check_dual():
    cuts = {9: 8, 10: 8, 11: 8, 12: 20, 13: 24, 14: 24,
            18: 8, 20: 8, 22: 8, 24: 20, 26: 24}
    packs = {(9, 14): 8, (10, 14): 8, (11, 14): 8,
             (12, 12): 10, (13, 13): 12}
    packs.update({(i, 54-i//2): w for i, w in zip(
        range(18, 37, 2), [8, 8, 8, 20, 24, 24, 20, 8, 8, 9])})
    total = [0] * 109
    for i, weight in cuts.items():
        assert weight > 0
        total[i] += weight
        total[54-i] += weight
        total[54] -= weight
    for (i, j), weight in packs.items():
        assert 0 < i <= j and weight > 0
        total[i] -= weight
        total[j] -= weight
        total[i+2*j] += weight
    assert {i: t for i, t in enumerate(total) if t} == {54: -160, 108: 137}
    return len(cuts) + len(packs)


def knots():
    # Ordinates are doubled to make them integral.
    xx = [0, 3, 27, 36, 39, 40, 41, 42, 45, 54, 72, 78, 80]
    yy = [0, 12, 68, 80, 86, 89, 93, 96, 102, 114, 126, 132, 135]
    table = dict(zip(xx, yy))
    table.update({162-x: 274-y for x, y in zip(xx, yy)})
    table[324] = 320
    data = sorted(table.items())
    assert all(x < u and y <= v for (x, y), (u, v) in zip(data, data[1:]))
    assert table[162] == 274 and table[324] == 320
    return data


def interpolate(table, s):
    for (x, y), (u, v) in zip(table, table[1:]):
        if x <= s <= u:
            return y + (s-x) * F(v-y, u-x)
    raise AssertionError(s)


def check_model(packing):
    table = knots()
    slope = 2 if packing else 1
    # The boundaries u=0, v=0 and u+slope*v=324 are among the lines.
    lines = [(a, b, i) for i, _ in table
             for a, b in [(1, 0), (0, 1), (1, slope)]]
    if packing:
        lines.append((1, -1, 0))
    vertices = set()
    for (a, b, c), (x, y, z) in combinations(lines, 2):
        det = a*y - b*x
        if not det:
            continue
        u, v = F(c*y-b*z, det), F(a*z-c*x, det)
        if min(u, v) < 0 or u + slope*v > 324 or (packing and u > v):
            continue
        vertices.add((u, v))
    for u, v in vertices:
        gap = (interpolate(table, u) + interpolate(table, v)
               - interpolate(table, u + slope*v))
        assert gap <= 0 if packing else gap >= 0, (u, v, gap)
    return len(vertices)


def check_product():
    # Consecutive rational bounds on the smaller root of q^2-3q+1.
    lo, hi = F(381966, 10**6), F(381967, 10**6)
    assert lo**2 - 3*lo + 1 > 0 > hi**2 - 3*hi + 1
    assert lo > F(3, 8)
    assert (1 + F(1, 1000))*hi**96*2**133 < 1
    assert (2**10 - 1)*2 < 2**11
    levels = 1 + 12*(2**10 - 1)**2
    assert 2**120 * 3 > 4 * 2**96 * levels
    assert (2**11)**12 == 2**132
    # q^{-j} times the maximum absolute coordinate error.
    e = F(1, 2**300)
    w = F(1, 2**1060)
    mass = F(1)
    for _ in range(96):
        assert e < F(1, 1000)
        assert (2-hi-e) > F(3, 2)*(1+e)
        assert (2-lo+e) < 2*(1-e)
        assert (3*e+2*F(1, 2**302))/lo <= 8*e+6*F(1, 2**302)
        e = 8*e + 6*F(1, 2**302)
        mass -= 605*w
        w *= 1210
    assert e < F(1, 1000)
    assert mass > F(15, 16)
    assert mass*F(4, 3) > 1
    return 96


def cantor_value(n, numerator, denominator):
    """Evaluate f on a rational grid by exact first-digit recursion.

    A state (a,b) represents (a+b*sqrt(D))/(2*n*denominator).
    The transformation after removing the first digit multiplies
    by 1/Q=(n+2+sqrt(D))/2. A repeated state gives a geometric tail.
    """
    D = n*(n+4)
    B = n+1
    H = denominator
    p = (-n*H, H)
    Q = (n*H*(n+2), -n*H)

    def nonnegative(a, b):
        if a >= 0:
            return b >= 0 or a*a >= D*b*b
        return b > 0 and D*b*b >= a*a

    a, b = 2*n*numerator, 0
    prefixes = [F(0)]
    seen = {}
    while (a, b) not in seen:
        step = len(prefixes)-1
        seen[a, b] = step
        assert step < 10000
        assert nonnegative(a, b) and nonnegative(2*n*H-a, -b)
        i = max(j for j in range(B)
                if nonnegative(a-j*p[0], b-j*p[1]))
        u, v = a-i*p[0], b-i*p[1]
        if nonnegative(u-Q[0], v-Q[1]):
            return prefixes[-1] + F(i+1, B**(step+1))
        prefixes.append(prefixes[-1] + F(i, B**(step+1)))
        a, b = (n+2)*u + D*v, u + (n+2)*v
        assert a % 2 == 0 and b % 2 == 0
        a, b = a//2, b//2
    start = seen[a, b]
    period = len(prefixes)-1-start
    return prefixes[start] + (prefixes[-1]-prefixes[start]) / (1-F(1, B**period))


def check_general():
    counts = dict(k_values=0, crossing_tests=0, cantor_packing=0,
                  cantor_splitting=0, transfer_steps=0)
    H = 36
    for n in range(1, 11):
        k, B = n+2, n+1
        counts["k_values"] += 1
        a = F(1)
        b = a + (F(1, B)+F(1, n))/2
        x, y = a/B, n*a/B
        for _ in range(24):
            u, v = (b-a+x)/2, n*(b-a+y)/B
            assert x < u < b-a and y < v < n*(b-a)
            assert u + (a-x) + u == b and a-x <= n*u
            assert (a-y) + v + v/n == b and a-y <= v/n
            x, y = u, v
            counts["transfer_steps"] += 1
        values = [cantor_value(n, i, H) for i in range(H+1)]
        assert values[0] == 0 and values[-1] == 1
        assert values == sorted(values)
        assert all(values[i]+values[H-i] == 1 for i in range(H+1))
        for i in range(1, H):
            for j in range(1, H-i+1):
                assert values[i+j] <= values[i]+values[j]
                counts["cantor_splitting"] += 1
                for h in range(1, H-i-j+1):
                    fits = any(i <= m*h and j <= (B-m)*h for m in range(1, B))
                    crosses = any((t-1)*h < i and (k-t-1)*h < j
                                  for t in range(1, k))
                    assert fits != crosses
                    counts["crossing_tests"] += 1
                    if fits:
                        assert values[i]+values[j] <= values[i+j+h]
                        counts["cantor_packing"] += 1
    return counts


if __name__ == "__main__":
    print(json.dumps({
        "weighted_rows": check_dual(),
        "splitting_vertices": check_model(False),
        "packing_vertices": check_model(True),
        "product_transfers": check_product(),
        **check_general(),
    }, sort_keys=True))
