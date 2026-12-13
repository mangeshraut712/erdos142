#!/usr/bin/env python3
"""Check the sharp equal-arc extraction and its geometric limitations."""

from cmath import exp
from itertools import product
from math import isqrt, pi


def arc_masks(values, p, parts):
    # An arc of length 1/parts contains floor(p/parts) or ceil(p/parts)
    # consecutive residues. Each possible interval occurs by rotation.
    return {
        sum(1 << i for i, v in enumerate(values) if (v - start) % p < width)
        for start in range(p)
        for width in {p // parts, (p + parts - 1) // parts}
    }


def semicircle_masks(values, p):
    # Independently scan rotations on the doubled residue grid. Membership
    # changes only when an endpoint crosses an input phase. Every endpoint
    # event is integral in this grid, and half-open arcs agree with the
    # limit from the left there.
    return {
        sum(1 << i for i, v in enumerate(values) if (2 * v - start) % (2 * p) < p)
        for start in range(2 * p)
    }


def check_prime_windows(p):
    roots = [exp(2j * pi * v / p) for v in range(p)]
    pairs = []
    for assignment in product(range(3), repeat=p):
        host = sum(1 << i for i, s in enumerate(assignment) if s)
        occupied = sum(1 << i for i, s in enumerate(assignment) if s == 2)
        if occupied and occupied != host:
            pairs.append((host, occupied, host.bit_count(), occupied.bit_count()))

    for c, t in product(range(p), repeat=2):
        if not (c or t):
            continue
        values = [(c * x * x + t * x) % p for x in range(p)]
        partitions = {parts: arc_masks(values, p, parts) for parts in range(2, 7)}
        assert partitions[2] == semicircle_masks(values, p)
        phase_sums = {
            mask: sum(roots[v] for i, v in enumerate(values) if mask & (1 << i))
            for mask in range(1 << p)
        }
        for host, occupied, n, size in pairs:
            # All discrepancies have common denominator n^2. Only the
            # character evaluation and the comparison tolerance use floats.
            correlation = abs(n * phase_sums[occupied] - size * phase_sums[host])
            for parts, masks in partitions.items():
                best = max(
                    n * (occupied & mask).bit_count() - size * (host & mask).bit_count()
                    for mask in masks
                )
                assert parts * best + 1e-10 >= correlation, (parts, p, c, t, host, occupied)
    return len(pairs) * (p * p - 1)


def check_sharp_example():
    # Two antipodal points with one hole saturate the semicircle bound.
    masks = semicircle_masks((0, 1), 2)
    assert masks == {1, 2}
    best = max(2 * (mask & 1).bit_count() - mask.bit_count() for mask in masks)
    assert 2 * best == 1 * 1 + (-1) * (-1)

    # One of four equally weighted roots of unity is a hole.
    phases = ((1, 0), (0, 1), (-1, 0), (0, -1))
    residual_numerators = (1, 1, 1, -3)
    real, imag = (
        sum(weight * phase[i] for weight, phase in zip(residual_numerators, phases))
        for i in range(2)
    )
    # Common denominator 16, and every quarter contains precisely one root.
    assert real * real + imag * imag == (4 * max(residual_numerators)) ** 2


def check_quadratic_boundary():
    p = 1_000_003
    assert all(p % d for d in range(2, isqrt(p) + 1))
    quarter = bytearray(4 * (x * x % p) < p for x in range(p))
    n = sum(quarter)
    leaving = sum(quarter[x] and not quarter[(x + 1) % p] for x in range(p))
    assert (n, leaving) == (250001, 187125)
    # With this quarter as the existing host, repeating the phase places
    # every host point in the first unrotated cell.
    mass = [0] * 4
    for x in range(p):
        if quarter[x]:
            mass[(4 * (x * x % p)) // p] += 1
    assert mass == [n, 0, 0, 0]
    print(f"At p={p}, the quarter has {n} points and {leaving} leave at step 1.")


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    check_sharp_example()
    checked = sum(check_prime_windows(p) for p in (5, 7))
    print(f"Checked {checked} prime-field cases for each of 2, 3, 4, 5, and 6 arcs.")
    check_quadratic_boundary()
