"""Rational checks of B13--B17 without numerical Fourier transforms."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
import json
from math import prod


def coefficients(p, vector):
    """Fourier coefficients of the nonnegative function |sum v_j e(jx/p)|^2."""
    result = [0]*p
    for i, x in enumerate(vector):
        for j, y in enumerate(vector):
            result[(i-j) % p] += x*y
    return result


def square_polynomials(stats):
    # Rational, signed Fourier coefficients for nonnegative w. Here the
    # general mean Lambda(w,w,w)/a^2 replaces the diagonal 1/(aP) in B14.
    for p in (5, 7, 9, 11, 13):
        for value in product((-1, 0, 1), repeat=3):
            raw = coefficients(p, (1, *value))
            factor = F(raw[0], sum(t*t for t in raw))
            c = [x*factor for x in raw]
            a = c[0]
            assert sum(x*x for x in c) == a
            full = sum(x*x*c[-2*i % p] for i, x in enumerate(c))
            for kernel in ((1,), (1, 1), (1, 2, 1), (1, 2, 3, 2, 1)):
                base = coefficients(p, kernel)
                kappa = [F(x, base[0]) for x in base]
                g = [x*y for x, y in zip(c, kappa)]
                support = {i for i in range(p) if g[i]}
                diffs = {(x-y) % p for x, y in product(support, repeat=2)}
                spectrum = [F(0)]*p
                for i, j in product(support, repeat=2):
                    spectrum[(j-i) % p] += g[i]*g[j]*c[(-i-j) % p]
                mean = sum(x*x*c[-2*i % p] for i, x in enumerate(g))
                assert spectrum[0] == mean
                assert all(abs(t) <= mean for t in spectrum)
                assert all(i in diffs or not x for i, x in enumerate(spectrum))
                pairing = sum(x*y for x, y in zip(c, g))
                assert mean*len(diffs)*a >= sum(spectrum)*a >= pairing**2
                assert pairing >= a**2
                stats["positive_endpoint_tests"] += 1
                stats["negative_fourier_coefficients"] += sum(x < 0 for x in c)
                for step in range(1, (p+1)//2):
                    region = {0, step, p-step}
                    d = {i for i in region if -2*i % p in region}
                    eta = sum(x*x for i, x in enumerate(c) if i not in region)/a
                    beta = sum(c[i]**4 for i in region-d)/a**3
                    err = sum((1-kappa[i]**2)*c[i]**2*abs(c[-2*i % p]) for i in d)
                    gap = mean-full-err-a*a*eta
                    assert gap <= 0 or gap**2 <= a**4*beta*eta
                    stats["tail_tests"] += 1


def kernel_aliasing(stats):
    # Test the Cauchy bound on each preimage after squaring both sides.
    for p, generators in ((5, (1,)), (7, (1, 1)), (13, (4, 7)), (9, (0, 3))):
        def project(n):
            return sum(x*y for x, y in zip(n, generators)) % p

        dim = len(generators)
        for q in range(1, 6):
            axis = range(1-q, q)
            u = {n: prod(q-abs(x) for x in n) for n in product(axis, repeat=dim)}
            squared = Counter()
            for n, v in u.items():
                squared[project(n)] += v*v
            norm = sum(squared.values())
            assert norm == (q*(2*q*q+1)//3)**dim
            for j in product(range(-q, q+1), repeat=dim):
                inner = Counter()
                for n, v in u.items():
                    shifted = tuple(x+y for x, y in zip(n, j))
                    inner[project(n)] += v*u.get(shifted, 0)
                for z, dot in inner.items():
                    assert dot**2 <= squared[z]*squared[(z+project(j)) % p]
                    stats["preimage_checks"] += 1
                total = sum(inner.values())
                assert q*q*(norm**2-total**2) <= 3*sum(x*x for x in j)*norm**2
                stats["kernel_checks"] += 1
                stats["aliased_kernels"] += len(squared) < len(u)


def actual_indicators(stats):
    # Every nonzero difference occurs exactly once. Orthogonality then
    # gives |c_t|^2=(m-1)/P^2 at every nonzero t, without phase rounding.
    examples = ((7, (0, 1, 3)), (13, (0, 1, 3, 9)), (21, (0, 1, 4, 14, 16)),
                (31, (0, 1, 3, 8, 12, 18)), (57, (0, 1, 3, 13, 32, 36, 43, 52)))
    for p, sites in examples:
        m = len(sites)
        diffs = Counter((x-y) % p for x, y in product(sites, repeat=2))
        assert all(diffs[t] == 1 for t in range(1, p))
        assert all((2*x-y) % p not in sites for x, y in product(sites, repeat=2)
                   if x != y)
        a = F(m, p)
        mass = F(m-1, p*p)
        assert a*a+(p-1)*mass == a
        for i in range(1, (p+1)//2):
            region = {0, i, p-i}
            if (-2*i) % p in region:
                continue
            eta = (p-len(region))*mass/a
            beta = 2*mass**2/a**3
            gap = a-1/(a*p)-eta
            assert gap <= 0 or gap**2 <= beta*eta
            stats["cyclic_indicator_checks"] += 1

    # Restricted ternary digits 0,1 give a cyclically admissible set:
    # 0+0-2*1 and 1+1-2*0 are of magnitude two, so there is no carry.
    # Its two occupied residues modulo three are equally numerous.
    for depth in range(9, 41):
        p, m = 3**depth, 2**depth
        a = F(m, p)
        # Take F=V=T the subgroup of order three. Orthogonality on that
        # subgroup computes the mass, and beta=0.
        eta = 1-F(3*2*(m//2)**2, p*m)
        assert p*a*a >= 12 and eta >= a/(256*3*9)
        assert a/3 <= 1/(a*p)+eta
        stats["separated_subgroup_checks"] += 1
        q = 216
        if p*a*a >= 36*q:
            assert eta >= a/(18*q)
            stats["progression_core_checks"] += 1


def enlargement(stats):
    for j in (1, 2, 5, 11):
        scale = 6*j+1
        generators = [scale*5**i for i in range(4)]
        p = 20*sum(generators)+1
        for row in product(range(-3, 4), repeat=len(generators)):
            if any(row):
                x = sum(s*t for s, t in zip(row, generators)) % p
                assert min(x, p-x) > 3*j
        region = {(h+sum(s*t for s, t in zip(row, generators))) % p
                  for row in product((-1, 0, 1), repeat=len(generators))
                  for h in range(-j, j+1)}
        internal = {t for t in region if -2*t % p in region}
        assert internal == {t % p for t in range(-(j//2), j//2+1)}
        stats["expanded_region_sites"] += len(region)
        q = 216*j**3
        assert F(6*j**3, q*q) == F(1, 36*q)


def main():
    stats = Counter()
    square_polynomials(stats)
    kernel_aliasing(stats)
    actual_indicators(stats)
    enlargement(stats)
    assert stats["aliased_kernels"] and stats["negative_fourier_coefficients"]
    assert stats["progression_core_checks"]
    return stats


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run these checks without Python optimization.")
    print(json.dumps(main(), sort_keys=True))
