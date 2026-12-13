#!/usr/bin/env python3
"""Finite checks for the local phase transfer, chart selector, and alteration."""

from cmath import exp
from fractions import Fraction
from itertools import product
from math import gcd, pi
from random import Random


def unit(theta):
    return exp(2j * pi * theta)


def transform(values):
    n = len(values)
    return [sum(z * unit(-k * x / n) for x, z in enumerate(values)) / n for k in range(n)]


def check_rounding():
    count = 0
    for p in (5, 13, 29, 53):
        for v, r in product((-2, 0, 3), (-0.5, -0.23, 0.0, 0.27, 0.5)):
            g = [unit(r * min(x, p - x) / p) for x in range(p)]
            coeffs = transform(g)
            assert sum(map(abs, coeffs)) < 3
            for n in range((p + 1) // 2):
                synthesized = sum(coeff * unit((k + v) * n / p) for k, coeff in enumerate(coeffs))
                assert abs(synthesized - unit((v + r) * n / p)) < 1e-10
                count += 1
    return count


def check_local_transfer():
    p, n = 17, 8
    host = (0, 1, 2, 4, 5, 6, 7)
    field_phases = [
        [unit(((c * x * x + t * x) % p) / p) for x in host]
        for c, t in product(range(p), repeat=2) if c or t
    ]
    local_phases = []
    for q, error in product((1, 2, 3, 4, 5), (0, 1 / (1000 * n * n))):
        alpha = 3 / p + 1 / q + error
        local_phases.append((q, error, [unit(alpha * x * x + 0.173 * x) for x in host]))
    count = 0
    for mask in range(1, (1 << len(host)) - 1):
        a = mask.bit_count() / len(host)
        f = [(bool(mask & (1 << i)) - a) / len(host) for i in range(len(host))]
        bound = max(abs(sum(x * y for x, y in zip(f, phase))) for phase in field_phases)
        for q, error, phase in local_phases:
            delta = abs(sum(x * y for x, y in zip(f, phase)))
            loss = 4 * pi * a * (1 - a) * n * n * abs(error)
            assert delta <= 3 * q**0.5 * bound + loss + 1e-10
            count += 1
    return count


def check_chart_selection():
    p, n = 23, 9
    # Three linear charts with unequal masses, including charts on which the
    # selected phase is constant. All discrepancies are normalized by n^2.
    charts = [(range(1), 0, 0), (range(1, 5), 0, 3), (range(5, 9), 2, 1)]
    prepared = []
    for points, c, t in charts:
        vals = [(c * x * x + t * x) % p for x in points]
        cells = {0} | {
            sum(1 << x for x, v in zip(points, vals) if (2 * v - start) % (2 * p) < p)
            for start in range(2 * p)
        }
        prepared.append(([(x, unit(v / p)) for x, v in zip(points, vals)], cells))
    for mask in range(1, (1 << n) - 1):
        size = mask.bit_count()
        delta = 0.0
        choices = []
        for phases, cells in prepared:
            delta += abs(sum((n * bool(mask & (1 << x)) - size) * z for x, z in phases))
            discrepancy, cell = max((n * (mask & cell).bit_count() - size * cell.bit_count(), cell)
                                    for cell in cells)
            denom = Fraction(1, len(charts)) + Fraction(cell.bit_count(), n)
            choices.append((discrepancy, denom))
        assert 2 * sum(d for d, _ in choices) + 1e-10 >= delta
        assert 4 * max(d / den for d, den in choices) + 1e-10 >= delta
    return (1 << n) - 2


def check_residue_charts():
    count = 0
    for p in (13, 29, 53):
        n = p // 2
        for q in range(1, p):
            inv = pow(q, -1, p)
            for r in range(min(n, q)):
                expected = [x for x in range(n) if x % q == r]
                actual = [x for x in range(n) if ((x - r) * inv) % p <= (n - 1 - r) // q]
                assert expected == actual
                count += 1
    return count


def check_incomplete_sums():
    p, q = 29, 5
    n = p // 4
    count = 0
    for sign, c, t in product((-1, 1), (0, 1, 7), (0, 3, p - 1)):
        actual = sum(unit(sign * x * x / q + (c * x * x + t * x) / p) for x in range(n))
        if c:
            modulus = p * q
            numerator = sign * p + c * q
            assert gcd(numerator, modulus) == 1
            coeffs = transform([unit((numerator * x * x % modulus) / modulus) for x in range(modulus)])
            assert all(abs(abs(z) - modulus**-0.5) < 1e-10 for z in coeffs)
            synthesized = sum(z * sum(unit((k + t * q) * x / modulus) for x in range(n))
                              for k, z in enumerate(coeffs))
        else:
            coeffs = transform([unit((sign * x * x % q) / q) for x in range(q)])
            assert all(abs(abs(z) - q**-0.5) < 1e-10 for z in coeffs)
            synthesized = sum(z * sum(unit((k / q + t / p) * x) for x in range(n))
                              for k, z in enumerate(coeffs))
        assert abs(actual - synthesized) < 1e-9
        count += 1
    return count


def check_alteration():
    p, q = 1009, 31
    n = p // 4
    rho = p**(-9/20)
    z = [unit((x * x % q) / q) for x in range(n)]
    probs = [rho * (1 + value.real) for value in z]
    signal = sum((prob - rho) * value.conjugate() for prob, value in zip(probs, z)) / n
    predicted = rho * (1 + sum(value.conjugate()**2 for value in z) / n) / 2
    assert abs(signal - predicted) < 1e-12
    rng = Random(13)
    sampled = {x for x, prob in enumerate(probs) if rng.random() < prob}

    def progressions(points):
        return [(x, h) for x in points for h in range(1, p)
                if all((x + j * h) % p in points for j in (1, 2, 3))]

    original = progressions(sampled)
    assert original
    retained = sampled - {x for x, _ in original}
    assert retained and not progressions(retained)
    assert len(sampled) - len(retained) <= len(original)
    return len(sampled), len(retained)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    print(f'{check_rounding()} linear frequency reconstructions passed.')
    print(f'{check_local_transfer()} rational-curvature transfer inequalities passed.')
    print(f'{check_chart_selection()} chart selection cases passed.')
    print(f'{check_residue_charts()} residue-chart descriptions passed.')
    print(f'{check_incomplete_sums()} quadratic sum completions passed.')
    sampled, kept = check_alteration()
    print(f'Finite sampling and deletion check retained {kept} of {sampled} sampled points.')
