"""Exact rational witnesses for the two antipodal arc length converse."""

from fractions import Fraction as F
import json
from math import comb, exp, log, sqrt


def check_widths(denominator):
    third_orbits = chord_witnesses = 0
    for ia in range(1, denominator):
        a = F(ia, denominator)
        for ib in range(1, min(ia, denominator - ia) + 1):
            b = F(ib, denominator)
            if a + b < F(5, 9) or (a, b) == (F(1, 3), F(2, 9)):
                continue
            if a > F(1, 3):
                orbit = [-F(1, 6), F(1, 6), F(1, 2)]
                assert all(-a/2 < x < a/2 for x in orbit[:2])
                assert abs(orbit[2] - F(1, 2)) < b/2
                assert all((orbit[(j+1) % 3] - orbit[j]) % 1 == F(1, 3) for j in range(3))
                third_orbits += 1
                continue
            q = (1 - a - b)/2
            h = (q + min(b, F(1, 4), (1+a+b)/6))/2
            lower = max(-a/2, F(1, 2)-2*h-b/2)
            upper = min(a/2-h, F(1, 2)-3*h+b/2)
            assert lower < upper
            x = (lower + upper)/2
            z = x + 2*h - F(1, 2)
            assert -a/2 < x < x+h < a/2
            assert -b/2 < z < z+h < b/2
            assert z < x and z + F(1, 2) == x+2*h
            # Test the ordered chord inequality with several convex functions.
            for f in (abs, lambda t: t*t, lambda t: t**4):
                assert f(z+h)-f(z) <= f(x+h)-f(x)
            chord_witnesses += 1
    return third_orbits, chord_witnesses


def check_slab_estimates():
    # The reserved pair has range below 3. A fair binomial smoothing
    # variable of mesh 1/32 can overlap at most 97 translates of this range.
    for m in range(151):
        counts = [comb(m, j) for j in range(m+1)]
        peak = counts[m//2]
        assert peak**2 * (1+m) <= 4**m
        assert max(counts) == peak
        for left in range(-48, m+1, 7):
            assert sum(counts[max(0, left):max(0, left+97)]) <= 97*peak

    base = log(9/5)
    checks = 0
    for size_exponent in (10, 100, 1000, 10000, 100000):
        optimal = sqrt(2*size_exponent/base)
        for dimension in range(2, int(4*optimal)+2):
            loss = base*dimension+2*size_exponent/dimension
            remainder = base*(dimension-optimal)**2/dimension
            assert abs(loss-2*base*optimal-remainder) < 1e-10
            assert sqrt(dimension/optimal)*exp(-remainder) <= 2
            checks += 1
    return checks


def main():
    orbits = chords = 0
    for denominator in (18, 27, 36, 53, 72, 101):
        n_orbits, n_chords = check_widths(denominator)
        orbits += n_orbits
        chords += n_chords
    assert chords > 0 and orbits > 0
    assert F(1, 3) + F(2, 9) == F(5, 9)
    print(json.dumps({"order_three_witnesses": orbits, "ordered_chord_witnesses": chords,
                      "binomial_sizes": 151, "dimension_checks": check_slab_estimates()}))


if __name__ == "__main__":
    main()
