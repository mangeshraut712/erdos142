"""Check the finite identities in U44--U46 using integer and rational arithmetic.

The small cyclic model tests projections, signs, supports, counts and moments.
The asymptotic window and density estimates use the proof in the manuscript.
"""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd
import json


def near_zero(a, p):
    return min(a % p, (-a) % p)


def gauss_checks(stats):
    # Nonzero differences give full sets of roots. The p diagonal pairs
    # add p more terms at the trivial root, giving squared modulus p.
    for p in (3, 5, 7, 11, 13, 17):
        for a, b in product(range(1, p), range(p)):
            vals = [(a*x*x + b*x) % p for x in range(p)]
            diffs = Counter((x-y) % p for x in vals for y in vals)
            assert diffs == Counter({j: p-1+p*(j == 0) for j in range(p)})
            stats["quadratic_sums"] += 1
        for h, j in product(range(1, p), repeat=2):
            vals = [(j*(x-h)**2 - j*x*x) % p for x in range(p)]
            assert sorted(vals) == list(range(p))
            stats["canceling_harmonics"] += 1


def parameter_checks(stats):
    for t in (2**i for i in range(1, 15)):
        m = 16*t*t + 1
        a, b = 4*t, Fraction(m-4*t, m-1)
        assert a+(m-1)*b == m and 0 < b < 1
        center = (a*a+(m-1)*b*b)/m
        other = (2*a*b+(m-2)*b*b)/m
        assert center == 1+Fraction((4*t-1)**2, m-1)
        assert 2-Fraction(1, 2*t) < center < 2
        assert other == (m-center)/(m-1) < 1
        assert Fraction(a*a, m) == 1-Fraction(1, m)
        stats["linear_profiles"] += 1
    assert 2+2*Fraction(2, 3) < 4
    assert Fraction(1, 3)-Fraction(1, 4) == Fraction(1, 12)


def base_distances(modulus, base):
    # End at the first i with base^i >= modulus, without using logarithms.
    factors = [1]
    while factors[-1] < modulus:
        factors.append(factors[-1]*base)
    return [max(Fraction(near_zero(x*f, modulus), modulus) for f in factors)
            for x in range(modulus)]


def bohr_checks(stats):
    for modulus in range(3, 104, 2):
        for base in (2, 3, 5, 7, 10, 16, 23):
            dist = base_distances(modulus, base)
            assert dist[0] == 0 and min(dist[1:]) >= Fraction(1, 4*base)
            stats["coordinate_lists"] += 1
            stats["noncoprime_lists"] += gcd(base, modulus) > 1

    # Positive rational majorants for absolute Fourier coefficients.
    # Push them through multiplication of frequencies and convolution,
    # including zero and nonprimitive characters on composite groups.
    for size in (9, 15, 21, 27, 35):
        full = range(size)
        for denom in (8, 10, 12):
            interval = [x for x in full if near_zero(x, size)*denom <= size]
            mass = Fraction(len(interval), size)
            coeffs = [mass]+[min(mass, Fraction(1, 2*near_zero(i, size)))
                             for i in range(1, size)]
            assert sum(coeffs) <= 1+size.bit_length()
            for chars in ((1,), (3, 5), (0, 7, 3), (5, 1, 2)):
                bohr = [x for x in full if all(x*i % size in interval for i in chars)]
                assert Fraction(len(bohr), size) >= Fraction(1, 2*denom)**len(chars)
                product_bound = [1]+[0]*(size-1)
                for freq in chars:
                    image = [0]*size
                    for j, bound in enumerate(coeffs):
                        image[j*freq % size] += bound
                    assert sum(image) == sum(coeffs)
                    product_bound = [
                        sum(image[i]*product_bound[(j-i) % size] for i in full)
                        for j in full]
                normalized = sum(product_bound)*Fraction(size, len(bohr))
                assert normalized <= (2*denom*(1+size.bit_length()))**len(chars)
                stats["bohr_majorants"] += 1


def cyclic_model(stats):
    p, m, p2 = 73, 5, 11
    size = p*m*p2
    group = list(product(range(p), range(m), range(p2)))
    assert len({(i % p, i % m, i % p2) for i in range(size)}) == size
    radius = 2
    visible = [x for x in range(p) if near_zero(x*x, p) <= radius]
    hidden = {j: [b for b in range(p2)
                  if near_zero(b*b, p2) <= (4 if j == 0 else 1)]
              for j in range(m)}
    occupied = {(x, j, b) for x in visible
                for j in range(m) for b in hidden[j]}
    assert {(x % p, 0, 0) for x in (-1, 0, 1)} <= occupied

    def add(a, b):
        return (a[0]+b[0]) % p, (a[1]+b[1]) % m, (a[2]+b[2]) % p2

    def sub(a, b):
        return (a[0]-b[0]) % p, (a[1]-b[1]) % m, (a[2]-b[2]) % p2

    # Average over DRC draws of order two. Simultaneous translation lets
    # us set the first anchor to zero in this difference calculation.
    fibers = {}
    for x, y in product(occupied, repeat=2):
        fibers.setdefault(sub(y, x), []).append(x)
    tilted = Counter()
    for points in fibers.values():
        tilted.update(sub(y, x) for x, y in product(points, repeat=2))
    assert tilted == Counter({h: len(xs)**2 for h, xs in fibers.items()})
    stats["tilted_differences"] = len(tilted)

    # Verify the base-n frequency description, including a margin
    # on both sides of the width. The second set freezes only j.
    base = 5
    dx, dj = base_distances(p, base), base_distances(m, base)
    subgroup = [(0, 0, b) for b in range(p2)]
    for v in (Fraction(1, 16*base), Fraction(1, 8*base), Fraction(3, 16*base)):
        actual = [a for a in group if max(dx[a[0]], dj[a[1]]) <= v]
        assert actual == subgroup
    for v in (Fraction(1, 8*m), Fraction(1, 4*m), Fraction(1, 2*m)):
        assert all((near_zero(j, m) <= m*v) == (j == 0) for j in range(m))
    stats["subgroup_widths"] = 6

    # F is stored in units of 1/p2, independent of the third coordinate.
    F = {(x, j): len(hidden[j]) for x in visible for j in range(m)}
    for a in group:
        count = sum(add(a, b) in occupied for b in subgroup)
        assert count == F.get(a[:2], 0)
        assert sum(F.get(add(a, b)[:2], 0) for b in subgroup) == count*p2
    density = Fraction(len(occupied), size)
    alpha = Fraction(len(visible), p)
    f0 = alpha*len(hidden[0])/(p2*density)
    assert max(Counter(a[1] for a in occupied).values()) == p*p2*density*f0
    assert Fraction(max(F.values()), p2) == density*f0/alpha

    # A nonzero first shift detects a sign error in the support formula.
    first, second = (3, 0, 1), (3, 0, 2)
    Y = [a for a in group if add(a, first) in occupied
         and add(a, second) in occupied]
    assert Y
    P = Counter(add(a, y) for a in occupied for y in Y)
    # Here P represents |Y| P and Q represents p2 |Y| Q.
    Q = {(x, j): sum(F.get(((x-a) % p, (j-i) % m), 0) for a, i, _ in Y)
         for x, j in product(range(p), range(m))}
    for x, j in Q:
        assert sum(P[x, j, b] for b in range(p2)) == Q[x, j]
    for j in range(m):
        assert sum(Q[x, j] for x in range(p)) == len(visible)*sum(
            len(hidden[(j-i) % m]) for _, i, _ in Y)
    assert sum((p2*P[a] - Q[a[:2]])**2 for a in group) == (
        p2**2*sum(value**2 for value in P.values())
        - p2*sum(value**2 for value in Q.values()))
    stats["projection_fibers"] = len(Q)
    pi = Counter(y[1] for y in Y)
    j0 = max(pi, key=pi.get)
    slice_total = sum(Q[x, j0] for x in range(p))
    omitted = [x for x in range(p) if 2*p*Q[x, j0] <= slice_total]
    level = {a for a, value in Q.items() if 2*p*value > slice_total}
    slice_set = {(x, j0) for x in range(p)}
    difference = level ^ slice_set
    assert len(slice_set - level) == len(omitted)
    assert len(omitted)*slice_total**2 <= 4*sum(
        (p*Q[x, j0]-slice_total)**2 for x in range(p))

    intersections = {}
    for y, yp in product(Y, repeat=2):
        intersections.setdefault(sub(y, yp), []).append(y)
    assert sum(map(len, intersections.values())) == len(Y)**2
    mixture = Counter()
    conditional_miss = Fraction(0)
    size_failure = Fraction(0)
    for h, points in intersections.items():
        assert set(points) == {y for y in Y if sub(y, h) in Y}
        weight = Fraction(len(points), len(Y)**2)
        hits = sum(y[1] == j0 for y in points)
        conditional_miss += weight*(1-Fraction(hits, len(points)))
        if 4*size*len(points) < len(Y)**2:
            size_failure += weight
        # X represents p2^2 X_h and R represents p2^2 |T_h| R_h.
        X = {}
        for (x, j), value in F.items():
            value2 = F.get(((x+h[0]) % p, (j+h[1]) % m), 0)
            if value2:
                X[x, j] = value*value2
        R = Counter()
        for (x, j), value in X.items():
            for y, i, _ in points:
                R[(x+y) % p, (j+i) % m] += value
        mixture.update(R)
        assert sum(R.values()) == len(points)*sum(X.values())
        if h[0]:
            assert all(near_zero(2*h[0]*(w+first[0]), p) <= 4*radius
                       for w, _ in R)
            assert len(R) <= m*(8*radius+1)
            stats["support_bounds"] += 1
            if h[1] == 0:
                common = sum((x+h[0]) % p in visible for x in visible)
                retained = (hits*len(hidden[0])**2
                            + (len(points)-hits)*len(hidden[1])**2)*common
                assert sum(R[x, j0] for x in range(p)) == retained
                cap = len(points)*max(F.values())**2
                assert abs(sum(R[a] for a in level)-retained) <= len(difference)*cap
                stats["middle_slice_bounds"] += 1
        # Compute all four-corner sums directly, without invoking R.
        counts = Counter(((a[0]-b[0]) % p, (a[1]-b[1]) % m)
                         for a, b in product(points, repeat=2))
        corner_sum = 0
        for (k, l), count in counts.items():
            for (x, j), value in X.items():
                corner_sum += (count*value*F.get(((x+k) % p, (j+l) % m), 0)
                               * F.get(((x+k+h[0]) % p, (j+l+h[1]) % m), 0))
        assert corner_sum == sum(value**2 for value in R.values())
        assert len(R)*corner_sum >= sum(R.values())**2
        stats["rectangle_identities"] += 1
    assert all(mixture[key] == value**2 for key, value in Q.items())
    assert conditional_miss == 1-Fraction(pi[j0], len(Y))
    assert size_failure <= Fraction(1, 4)
    stats["mixture_fibers"] = len(Q)


def main():
    stats = Counter()
    gauss_checks(stats)
    parameter_checks(stats)
    bohr_checks(stats)
    cyclic_model(stats)
    return stats


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run these checks without Python optimization.")
    print(json.dumps(main(), sort_keys=True))
