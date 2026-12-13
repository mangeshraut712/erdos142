"""Finite Fourier, ellipsoid and signed-sum checks for (B5) through (B8)."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
import json
from math import gcd, pi, sqrt

import numpy as np


@lru_cache(maxsize=None)
def interval_maximum(m):
    forbidden = [(1 << i) | (1 << (i+h)) | (1 << (i+2*h))
                 for h in range(1, m) for i in range(m-2*h)]
    return max(mask.bit_count() for mask in range(1 << m)
               if all(mask & edge != edge for edge in forbidden))


def progression_tests(stats):
    for p in (5, 7, 11):
        xs = np.arange(p)
        for mask in range(1, 1 << p):
            sites = [j for j in range(p) if mask & (1 << j)]
            if any((2*y-x) % p in sites for x, y in combinations(sites, 2)):
                continue
            if any((2*x-y) % p in sites for x, y in combinations(sites, 2)):
                continue
            word = np.isin(xs, sites).astype(float)
            a = word.mean()
            nu = np.abs(np.fft.fft(word)/p)**2/a
            assert abs(nu.sum()-1) < 1e-12
            for h in range(1, p):
                for z in (0, 1/7, -1/9):
                    averages = np.zeros(p, dtype=complex)
                    multipliers = np.zeros(p, dtype=complex)
                    for i in range(p):
                        averages += np.roll(word, -i*h)*np.exp(-2j*pi*i*z)
                        multipliers += np.exp(2j*pi*i*(xs*h/p-z))
                        m = i+1
                        lhs = np.dot(nu, np.abs(multipliers/m)**2)
                        assert abs(lhs*a - np.mean(np.abs(averages/m)**2)) < 1e-11
                        assert lhs*m <= interval_maximum(m)+1e-10
                        stats["modulated_averages"] += 1


def packing_tests(stats):
    # Test the covariance and the modulating phase for full and singular lists.
    for dim in (1, 2, 3):
        points = np.array(list(product((-1, 0, 1), repeat=dim)))
        for coeffs in (points, points[points[:, 0] == 1], points[:1]):
            weights = np.arange(1, len(coeffs)+1, dtype=float)
            weights /= weights.sum()
            mean = weights @ coeffs
            centered = coeffs-mean
            cov = (centered.T*weights) @ centered
            vals = np.linalg.eigvalsh(cov)
            vals = vals[vals > 1e-12]
            assert vals.sum() <= dim + 1e-12
            if len(vals) < dim:
                stats["singular_covariances"] += 1
            for m in (3, 7, 14):
                ratio = np.prod(np.sqrt(2*(1+625*m*m*dim*vals)))
                assert ratio <= (36*m*sqrt(dim))**dim
                horizon = int(np.ceil(ratio))
                theta = np.array([sqrt(i+2)/2 for i in range(dim)])
                # Pigeonholing at the known denominator keeps this check small.
                denominator = min(107, horizon+1)
                numerators = np.floor(theta*denominator).astype(int)
                candidates = np.arange(min(horizon, denominator)+1)
                lifts = np.outer(candidates, numerators) % denominator / denominator
                differences = lifts[:, None, :]-lifts[None, :, :]
                variances = np.sum((differences @ cov)*differences, axis=2)
                i, j = np.argwhere(np.tril(variances <= (25*m)**-2, -1))[0]
                h = i-j
                x = lifts[i]-lifts[j]
                omega = 0.37
                z = h*omega + mean @ x
                errors = np.linspace(-1, 1, len(coeffs))/(100*m*horizon)
                phases = omega + coeffs @ numerators / denominator + errors
                offsets = (h*phases-z+0.5) % 1-0.5
                assert weights @ (offsets**2) <= (20*m)**-2 + 1e-12
                values = np.exp(2j*pi*np.outer(offsets, np.arange(m))).mean(axis=1)
                assert weights @ (np.abs(values)**2) > 0.5
                stats["ellipsoid_returns"] += 1


def joint_grid_bounds(stats):
    for p in (11, 19, 43, 127):
        for v in range(2, 15):
            for u in range(1, v):
                if gcd(u, v) != 1:
                    continue
                distances = [max(min(x*n % p, -x*n % p) for n in (u, v))
                             for x in range(p)]
                for y in range(p//2+1):
                    # The arc count before the Laplace integral, with y/p radius.
                    good = sum(d <= y for d in distances)
                    assert good*p*v <= 8*v*y*y + 2*y*p + 3*v*v*p
                    stats["joint_grid_bounds"] += 1


def triangular_correction(stats):
    p, generators, radius = 1009, [13, 52, 208], 6
    lazy = Counter()
    for signs in product((-1, 0, 1), repeat=len(generators)):
        t = sum(s*g for s, g in zip(signs, generators)) % p
        lazy[t] += Fraction(2**signs.count(0), 4**len(generators))
    assert len(lazy) == 3**len(generators)
    for coeffs in product(range(-3, 4), repeat=len(generators)):
        if any(coeffs):
            t = sum(c*g for c, g in zip(coeffs, generators)) % p
            assert min(t, p-t) > 2*radius
            stats["excluded_relations"] += 1
    assert sum(lazy.values()) == 1 and lazy[0] == 2**(-len(generators))
    grid = np.arange(p)
    profile = np.maximum(1-np.minimum(grid, p-grid)/(radius+1), 0)
    idx = np.arange(1, 1+radius//2)
    factor = 2*np.dot(profile[idx], np.sqrt(profile[2*idx]))
    assert abs(profile.sum()-1-radius) < 1e-12
    assert np.fft.fft(profile).real.min() > -1e-12
    for m in (140, 151, 175, 184):
        a = m/p
        scale = ((1-1/(p*a*a))/factor)**(2/3)
        remainder = 1-a-a*scale*radius
        assert 0 < scale < 1 and remainder > 0
        c = -a*np.sqrt(scale*profile)
        c[0] = a
        for t, weight in lazy.items():
            if t:
                c[t] = sqrt(a*remainder*float(weight/(1-lazy[0])))
        assert np.dot(profile, c) < 0
        assert np.allclose(c, c[-grid])
        assert abs(np.sum(c*c)-a) < 1e-12
        assert abs(np.dot(c*c, c[-2*grid % p])-a/p) < 1e-12
        transform = np.fft.fft(c*c/a)
        assert np.max(np.abs(transform.imag)) < 1e-12
        assert np.min(transform.real) > -1e-12
        stats["cubic_corrections"] += 1
        stats["nonnegative_correlations"] += p


if __name__ == "__main__":
    counts = Counter()
    progression_tests(counts)
    packing_tests(counts)
    joint_grid_bounds(counts)
    triangular_correction(counts)
    print(json.dumps(counts, sort_keys=True))
