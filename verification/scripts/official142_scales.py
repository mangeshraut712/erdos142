"""Offline integer checks of digit fibers, symmetric layers, and slice incidence."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb, factorial, prod
import sys


def digit_layer(n, weight):
    return {sum(1 << bit for bit in bits) for bits in combinations(range(n), weight)}


def first_progression(values, k):
    ordered = sorted(values)
    for j, start in enumerate(ordered):
        for second in ordered[j + 1 :]:
            step = second - start
            if start + (k - 1) * step > ordered[-1]:
                break
            if all(start + index * step in values for index in range(2, k)):
                return [start + index * step for index in range(k)]
    return None


def exact_interval(n, k):
    masks = [
        sum(1 << (start + j * step) for j in range(k))
        for step in range(1, (n - 1) // (k - 1) + 1)
        for start in range(n - (k - 1) * step)
    ]
    for size in range(n, -1, -1):
        for subset in combinations(range(n), size):
            occupied = sum(1 << x for x in subset)
            if all(occupied & progression != progression for progression in masks):
                return subset


def fiber_checks():
    q, blocks, k = 4, 2, 3
    alphabet = range(q)
    grid = list(product(alphabet, repeat=blocks))
    digit_values = [sum(x * q**j for j, x in enumerate(row)) for row in grid]
    exact = set(exact_interval(q**blocks, k))
    occupancy = {row for row, value in zip(grid, digit_values) if value in exact}
    limit = len(exact_interval(q, k))
    fibers = [Counter(row[i] for row in occupancy) for i in range(blocks)]
    assert all(max(counts.values()) <= limit for counts in fibers)
    # For a uniform distribution, the entropy inequality can be verified before
    # taking logarithms, as a product of exact integer fiber sizes.
    count, tested = len(occupancy), 0
    for counts in fibers:
        assert prod(size**size for size in counts.values()) <= limit**count
    for first in range(1, 1 << q):
        for second in range(1, 1 << q):
            rectangle = {row for row in grid if first >> row[0] & 1 and second >> row[1] & 1}
            hits = len(rectangle & occupancy)
            if hits:
                assert max(first.bit_count(), second.bit_count()) * hits <= limit * len(rectangle)
                tested += 1
    return tested


def symmetric_checks():
    tests = 0
    for h in range(7):
        step = 2**h - 1
        if h:
            assert all((j * step).bit_count() == h for j in range(1, 2**h + 1))
        for n in range(max(1, 2*h), min(12, 2*h + 4) + 1):
            layer = digit_layer(n, h)
            assert first_progression(layer, 2**h + 1) is None
            tests += 1
    constants = {}
    for k in range(3, 9):
        h = (k - 1).bit_length() - 1
        n = 3*k*h + 3
        mask = (1 << n) - 1
        low = digit_layer(n, h)
        witness = first_progression(low | {mask ^ x for x in low}, k)
        constants[k] = 1 + (witness is None)
        if witness:
            assert all(x.bit_count() in (h, n - h) for x in witness)
            assert max(witness) - min(witness) == (k-1)*(witness[1]-witness[0])
    assert constants == {3: 1, 4: 2, 5: 1, 6: 2, 7: 2, 8: 2}
    return tests, constants


def falling(value, count):
    if value < count:
        return 0
    return factorial(value) // factorial(value - count)


def slice_checks():
    cases = 0
    for n, m in ((9, 2), (12, 2), (12, 3)):
        q, b = 1 << m, n // m
        for s in range(m, n-m+1):
            low = digit_layer(n, s)
            degree = {}
            for x in low:
                blocks = [(x >> (i*m)) & (q-1) for i in range(b)]
                degree[x] = sum(a+b_ == q-1 for a, b_ in combinations(blocks, 2))
            mean = Fraction(sum(degree.values()), len(low))
            second = Fraction(sum(c*c for c in degree.values()), len(low))
            two = Fraction(q*falling(s, m)*falling(n-s, m), falling(n, 2*m))
            three = Fraction(sum(comb(m, i)*falling(s, 2*m-i)*falling(n-s, m+i)
                                 for i in range(m+1)), falling(n, 3*m))
            four = Fraction(q*q*falling(s, 2*m)*falling(n-s, 2*m), falling(n, 4*m))
            assert mean == comb(b, 2)*two
            assert second == mean + 6*comb(b, 3)*three + 6*comb(b, 4)*four
            for k in (3, 4):
                subset = set()
                # Greedy is sufficient here: the weighted inequality is valid for
                # every progression-free subset, including near-full tiny slices.
                for x in sorted(low):
                    if not any(
                        all(x - t*d in subset for t in range(1, k))
                        for d in ((x-y) for y in subset)
                    ):
                        subset.add(x)
                interval_cap = len(exact_interval(q, k))
                total = sum(degree[x] for x in subset)
                assert q*total <= interval_cap*sum(degree.values())
                density = Fraction(len(subset), len(low))
                upper = Fraction(interval_cap, q)
                assert max(0, density-upper)**2*mean**2 <= density*(second-mean**2)
                cases += 1
    return cases


if __name__ == '__main__':
    assert sys.flags.optimize == 0, "run checks without -O"
    print("Digit-rectangle witnesses:", fiber_checks())
    tested, constants = symmetric_checks()
    print("Fixed-weight tests:", tested, "leading multiplicities:", constants)
    print("Exact Hamming-slice incidence tests:", slice_checks())
