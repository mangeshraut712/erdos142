"""Exact checks for the gap, digit product, scale profile, and AP discrepancy."""

from fractions import Fraction
from itertools import product
from math import prod


def ap_free(mask, length, k):
    for step in range(1, (length - 1) // (k - 1) + 1):
        starts = mask
        for index in range(1, k):
            starts &= mask >> (index * step)
        if starts:
            return False
    return True


def gap_checks():
    count = 0
    for n in range(1, 25):
        for m in range(1, n + 1):
            threshold = max(m - 1, (n - 1) // 2)
            for gap in range(threshold + 3):
                end = n + gap + m
                right = range(n + gap, end)
                occupied = set(range(n)).union(right)
                crossing = any(
                    x + 3 * d in right and x + d in occupied and x + 2 * d in occupied
                    for x in range(n)
                    for d in range(1, (end - 1 - x) // 3 + 1)
                )
                assert crossing == (gap < threshold), (n, m, gap)
                count += 1
    return count


def product_checks():
    count = 0
    for k in (3, 4, 5):
        for m, n in product(range(1, 6), repeat=2):
            for low in range(1 << m):
                if not ap_free(low, m, k):
                    continue
                for high in range(1 << n):
                    if not ap_free(high, n, k):
                        continue
                    combined = sum(low << (2 * m * b) for b in range(n) if high >> b & 1)
                    assert combined.bit_count() == low.bit_count() * high.bit_count()
                    assert ap_free(combined, 2 * m * n, k), (k, low, high)
                    count += 1
    return count


def exact_extremizers(n, k):
    best = 0
    sets = []
    for mask in range(1 << n):
        size = mask.bit_count()
        if size < best or not ap_free(mask, n, k):
            continue
        if size > best:
            best = size
            sets.clear()
        sets.append(mask)
    return best, sets


def progressions(n):
    for start in range(n):
        yield 1 << start, 1, 1
        for step in range(1, n - start):
            mask = 1 << start
            for size, x in enumerate(range(start + step, n, step), 2):
                mask |= 1 << x
                yield mask, size, step


def profile_checks(k):
    table = [exact_extremizers(n, k) for n in range(17)]
    r = [entry[0] for entry in table]
    for n in range(1, 17):
        for s in range(1, n + 1):
            assert 0 <= r[n] - r[n - s] <= r[s]
            if n >= 2 * s:
                t = (n // s).bit_length() - 2
                assert 2 * s * (1 << t) <= n < 4 * s * (1 << t)
                assert Fraction(r[s], r[n]) <= Fraction(1, r[1 << t])
    if k >= 4:
        for n in range(1, 9):
            assert r[2 * n] >= r[n] + r[(n + 1) // 2]
            assert 2 * r[2 * n] >= 3 * r[n]
        for n in range(1, 17):
            for m in range(1, n + 1):
                end = n + m + max(m - 1, (n - 1) // 2)
                if end <= 16:
                    assert r[end] >= r[n] + r[m]

    density = [Fraction(r[1 << j], 1 << j) for j in range(5)]
    for j in range(5):
        for length in range(1, 5 - j):
            assert density[j] >= density[j + length] >= density[j] * density[length - 1] / 2
            for h in range(1, 6 - j - length):
                direct = prod(density[i] / density[i + h] for i in range(j, j + length))
                other = prod(density[j + i] / density[j + i + length] for i in range(h))
                assert direct == other <= (2 / density[length - 1]) ** h

    count = 0
    profile_errors = [None]
    for n in range(1, 17):
        error = max(abs(Fraction(r[s], r[n]) - Fraction(s, n)) for s in range(n + 1))
        profile_errors.append(error)
        for pattern, size, step in progressions(n):
            for extremizer in table[n][1]:
                difference = Fraction((pattern & extremizer).bit_count(), r[n]) - Fraction(size, n)
                assert difference <= error
                assert -difference <= min((step + 1) * error, Fraction(1, step) + Fraction(1, n))
                count += 1

    for exponent in range(1, 5):
        n = 1 << exponent
        for h in range(1, exponent + 1):
            blocks = 1 << h
            m = n // blocks
            p = Fraction(r[n], blocks * r[m])
            bound = (1 - p + Fraction(1, blocks)) / p
            assert profile_errors[n] <= bound
        # The octave argument applies with any valid error, including the exact one.
        error = profile_errors[n]
        if error < Fraction(1, 2):
            for t in range(n // 2, n + 1):
                assert profile_errors[t] <= 2 * error / (Fraction(1, 2) - error)
    return count, r[16]


def sphere_checks():
    count = 0
    for q in range(1, 5):
        radix = 1 << q
        classes = {}
        for digits in product(range(radix // 2), repeat=q):
            radius = sum(x * x for x in digits)
            number = sum(x * radix**i for i, x in enumerate(digits))
            classes[radius] = classes.get(radius, 0) | (1 << number)
        for mask in classes.values():
            # Check midpoints by symmetric pairs in the actual shell.
            shell = []
            while mask:
                bit = mask & -mask
                shell.append(bit.bit_length() - 1)
                mask ^= bit
            values = set(shell)
            assert all(2 * middle - first not in values for middle in shell for first in shell if first != middle)
        assert len(classes) <= q * (radix // 2) ** 2
        count += len(classes)
    return count


if __name__ == "__main__":
    print(f"Full-interval gap checks: {gap_checks()}")
    print(f"Mixed-radix product checks: {product_checks()}")
    print(f"Behrend squared-norm classes: {sphere_checks()}")
    for k in (3, 4, 5):
        checked, at_16 = profile_checks(k)
        print(f"k={k}, r_k(16)={at_16}, extremizer/progression checks={checked}")
