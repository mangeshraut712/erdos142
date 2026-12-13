#!/usr/bin/env python3
"""Finite checks for the weak partitions and arithmetic encoding of (R1)."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random


def check_weak_approximation(matrix, tolerance):
    """Refine explicit row/column atoms by a full search over cut witnesses."""
    n = len(matrix)
    row = [0] * n
    col = [0] * n
    previous = None
    witnesses = 0
    while True:
        masses, positive = Counter(), Counter()
        for i, j in product(range(n), repeat=2):
            key = row[i], col[j]
            masses[key] += 1
            positive[key] += matrix[i][j]
        cell_mean = {key: Q(positive[key], count) for key, count in masses.items()}
        residual = [[matrix[i][j]-cell_mean[row[i], col[j]] for j in range(n)]
                    for i in range(n)]
        energy = sum(masses[key]*value*value for key, value in cell_mean.items()) / n**2
        if previous is not None:
            assert energy-previous > tolerance*tolerance
        previous = energy
        witness = None
        for rows, cols in product(range(1, 1 << n), repeat=2):
            discrepancy = abs(sum(residual[i][j] for i in range(n) if rows >> i & 1
                                  for j in range(n) if cols >> j & 1)) / n**2
            if discrepancy > tolerance:
                witness = rows, cols
                break
        if witness is None:
            assert witnesses <= 1/tolerance**2
            return witnesses
        rows, cols = witness
        row = [2*value+(rows >> i & 1) for i, value in enumerate(row)]
        col = [2*value+(cols >> j & 1) for j, value in enumerate(col)]
        witnesses += 1


def check_randomized_quantiles():
    # The auxiliary uniform subdivides every atomic interval proportionally.
    checks = 0
    for masses in product(range(4), repeat=4):
        if not sum(masses):
            continue
        total = sum(masses)
        for trial in range(8*total):
            u = Q(2*trial+1, 16*total)
            left = Q(0)
            for value, count in enumerate(masses):
                right = left+Q(count, total)
                if left < u < right:
                    w = (u-left)/(right-left)
                    assert 0 < w < 1 and left+w*(right-left) == u
                    recovered = next(i for i in range(4)
                                     if Q(sum(masses[:i+1]), total) >= u)
                    assert recovered == value
                    break
                left = right
            else:
                raise AssertionError("no atom contains quantile")
            checks += 1
    return checks


def check_cell_compatibility():
    # Three parity requirements with inconsistent sum. Edge-private randomness
    # may delete a subset of each allowed class.
    faces = list(combinations(range(3), 2))
    counts = [Counter() for _ in faces]
    hit = [Counter() for _ in faces]
    for vertices in product(range(4), repeat=3):
        for private in product(range(2), repeat=3):
            allowed = []
            for j, (left, right) in enumerate(faces):
                coarse = (vertices[left]//2, vertices[right]//2, private[j])
                counts[j][coarse] += 1
                ok = ((vertices[left]//2 ^ vertices[right]//2) == int(j == 1)
                      and (private[j] == 1 or vertices[left] % 2 == 0))
                allowed.append(ok)
                hit[j][coarse] += ok
            assert not all(allowed)
    admissible = [{a for a, n in count.items() if 6*good[a] > 5*n}
                  for count, good in zip(counts, hit)]
    for label in product(range(2), repeat=6):
        assert not all((label[l], label[r], label[3+j]) in admissible[j]
                       for j, (l, r) in enumerate(faces))


def check_arithmetic(modulus, length):
    fiber_counts = Counter()
    projections = [set() for _ in range(length)]
    for x in product(range(modulus), repeat=length):
        d, b = sum(x) % modulus, sum(i*z for i, z in enumerate(x)) % modulus
        fiber_counts[b, d] += 1
        for j in range(length):
            value = sum((i-j)*z for i, z in enumerate(x) if i != j) % modulus
            assert value == (b-j*d) % modulus
            if d == 0:
                missing = x[:j]+x[j+1:]
                assert missing not in projections[j]
                projections[j].add(missing)
    assert len(fiber_counts) == modulus**2
    assert set(fiber_counts.values()) == {modulus**(length-2)}
    assert all(len(face) == modulus**(length-1) for face in projections)
    return modulus**length


if __name__ == "__main__":
    rng = Random(142)
    changes = 0
    for size in (3, 4):
        for _ in range(20):
            matrix = [[rng.randrange(2) for _ in range(size)] for _ in range(size)]
            changes += check_weak_approximation(matrix, Q(1, 10))
    print(f"40 exact weak partitions; {changes} strictly verified energy increments")
    print(f"{check_randomized_quantiles()} atomic randomized-quantile recoveries")
    check_cell_compatibility()
    print("64 incompatible coarse cell assignments checked")
    total = sum(check_arithmetic(m, k) for m in (3, 4, 5, 7) for k in (3, 4, 5))
    print(f"{total} arithmetic tuples: balanced pair map and disjoint diagonal faces")
