#!/usr/bin/env python3
"""Exact finite checks for the nested Bohr localization argument."""
from fractions import Fraction
from itertools import product
from math import prod
from random import Random


def norm(value, prime):
    residue = value % prime
    return min(residue, prime - residue)


def tent_tests():
    prime, length = 113, 24

    def tent(value):
        return max(length - norm(value, prime), 0)

    for value in range(prime):
        cover = sum(tent(value - center) for center in (0, 18, -18))
        assert length * (norm(value, prime) <= length + length // 8) <= 2 * cover

    rng = Random(142)
    comparisons = 0
    for frequencies in [(1,), (1, 1), (1, -1, 2), (2, 3), (27, 54, -27)]:
        def weights(centers):
            return [prod(tent(f * h + shift) for f, shift in zip(frequencies, centers))
                    for h in range(prime)]

        original = weights([0] * len(frequencies))
        for _ in range(50):
            shifts = [rng.randrange(prime) for _ in frequencies]
            assert sum(weights(shifts)) <= sum(original)
            comparisons += 1
        for shift in range(prime):
            radius = max(norm(f * shift, prime) for f in frequencies)
            if radius <= length // 8:
                change = sum(abs(weight - original[(h + shift) % prime])
                             for h, weight in enumerate(original))
                assert change * length <= 6 * len(frequencies) * radius * sum(original)
                comparisons += 1
        for cell_width in (1, 2, 3, 5):
            cells = {}
            for x in range(prime):
                if original[x] == 0:
                    continue
                coordinates = [(f * x + prime // 2) % prime - prime // 2 for f in frequencies]
                address = tuple((c + length) // cell_width for c in coordinates)
                cells.setdefault(address, []).append(x)
            cell = max(cells.values(), key=len)
            small_bohr = {x for x in range(prime)
                          if all(norm(f*x, prime) < cell_width for f in frequencies)}
            assert {(x-cell[0]) % prime for x in cell} <= small_bohr
            assert len(small_bohr) * len(cells) * length**len(frequencies) >= sum(original)
            comparisons += 1
    return comparisons


def localization_tests():
    prime = 19
    rng = Random(20261211)
    nchecks = 0
    for j, fourth in [(-2, -1), (-1, -2), (-1, 2), (2, -1), (2, 3), (3, 2)]:
        u, v = 1 - j, j
        for _ in range(6):
            host = {x for x in range(prime) if rng.randrange(6)}
            occupied = {x for x in host if rng.randrange(3)}
            large = [0, 1, -1, 2, -2]
            small = [0, 1, -1]
            weight = [prod(max(6 - norm(f * h, prime), 0) for f in (1, 2))
                      for h in range(prime)]

            def triple(x, h):
                return (x % prime in occupied and (x+h) % prime in occupied
                        and (x+j*h) % prime in occupied and (x+fourth*h) % prime in host)

            for s, t in product(large, small):
                dx = s * pow(u, -1, prime) % prime
                dy = t * pow(v, -1, prime) % prime
                dv = dy - dx
                lhs = sum(weight[h] * triple(x + dx, h + dv)
                          for x, h in product(range(prime), repeat=2))
                rhs = sum(weight[(h-dv) % prime] * triple(x, h)
                          for x, h in product(range(prime), repeat=2))
                base = sum(weight[h] * triple(x, h)
                           for x, h in product(range(prime), repeat=2))
                assert lhs == rhs
                assert abs(lhs - base) <= len(occupied) * sum(
                    abs(weight[(h-dv) % prime] - weight[h]) for h in range(prime))
                nchecks += 1

            for x0, h0 in product((2, 5, 11), (0, 2, 4)):
                y0, z0 = x0+h0, x0+j*h0
                first = {s % prime for s in large if (x0 + s * pow(u, -1, prime)) % prime in occupied}
                third = {s % prime for s in large if (z0 + s) % prime in occupied}
                middle = {t % prime for t in small if (y0 + t * pow(v, -1, prime)) % prime in occupied}
                if not all((first, third, middle)):
                    continue
                localized_count = 0
                for s, t in product(large, small):
                    x = (x0 + s * pow(u, -1, prime)) % prime
                    y = (y0 + t * pow(v, -1, prime)) % prime
                    z = (u*x+v*y) % prime
                    assert z == (z0+s+t) % prime
                    localized_count += (x in occupied and y in occupied and z in occupied
                                        and norm(s+t, prime) <= 2)
                local = Fraction(localized_count, len(large)*len(small))
                paired = Fraction(sum((s+t) % prime in third for s, t in product(first, middle))
                                  * prime, len(first)*len(third)*len(middle))
                density_product = Fraction(len(first)*len(third)*len(middle),
                                           len(large)**2*len(small))
                assert local == density_product * Fraction(len(large), prime) * paired
                nchecks += 1
    return nchecks


def moment_tests():
    prime = 13
    rng = Random(3108)

    def correlation(f, g):
        return [sum(f[x] * g[(x+t) % prime] for x in range(prime)) for t in range(prime)]

    def convolution(f, g):
        return [sum(f[x] * g[(t-x) % prime] for x in range(prime)) for t in range(prime)]

    count = 0
    for _ in range(40):
        f = [rng.randint(-3, 3) for _ in range(prime)]
        g = [rng.randint(-3, 3) for _ in range(prime)]
        small1 = [int(norm(x, prime) <= 1) for x in range(prime)]
        small2 = [rng.randrange(2) for _ in range(prime)]
        weight = convolution(correlation(small1, small1), correlation(small2, small2))
        auto_f, auto_g, mixed = correlation(f, f), correlation(g, g), correlation(f, g)
        for k in (2, 4, 6):
            upper = (sum(w * x**k for w, x in zip(weight, auto_f))
                     * sum(w * x**k for w, x in zip(weight, auto_g)))
            for shift in range(prime):
                local = sum(weight[(t-shift) % prime] * mixed[t]**k for t in range(prime))
                assert local**2 <= upper
                count += 1
    return count


if __name__ == "__main__":
    print(f"PASS {tent_tests()} product-tent comparisons, "
          f"{localization_tests()} localization and normalization checks, "
          f"{moment_tests()} translated mixed moment inequalities")
