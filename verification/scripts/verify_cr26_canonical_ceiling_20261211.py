#!/usr/bin/env python3
"""Exact certificate and overlap checks, plus numerical single-basis diagnostics."""
from cmath import exp
from fractions import Fraction
from itertools import combinations, product
from math import isclose, isqrt, sqrt, tau


def chirp_moments(values):
    """Sum the cyclotomic traces of the second and fourth powers of |S|.

    The normalized trace of a nontrivial p-th root is -1/(p-1). Averaging
    over its conjugates permutes all (c,t), so it preserves either total.
    """
    p = len(values)
    second = fourth = 0
    for c in range(p):
        for t in range(p):
            phase = [(c*x*x + t*x) % p for x in range(p)]
            differences = [0] * p
            for x, gx in enumerate(values):
                for y, gy in enumerate(values):
                    differences[(phase[x] - phase[y]) % p] += gx * gy
            total = sum(differences)
            second += p * differences[0] - total
            fourth += p * sum(v*v for v in differences) - total*total
    divisor = p*p*(p-1)
    return Fraction(second, divisor), Fraction(fourth, divisor)


def check_moments():
    cases = 0
    for p in (5, 7, 11, 13):
        for values in ([0]*p, [1]*p, [1]+[0]*(p-1),
                       [x % 3 - 1 for x in range(p)],
                       [(3*x*x + 4*x + 2) % 7 - 3 for x in range(p)]):
            energy = sum(v*v for v in values)
            assert chirp_moments(values) == (energy, 2*energy**2 - sum(v**4 for v in values))
            cases += 1
    return cases


def check_gauss_overlaps():
    """Count differences in every distinct-curvature overlap polynomial."""
    cases = 0
    for p in (5, 7, 11, 13):
        for curvature_difference in range(1, p):
            for linear_difference in range(p):
                phase = [(curvature_difference * x * x + linear_difference * x) % p
                         for x in range(p)]
                differences = [0] * p
                for first in phase:
                    for second in phase:
                        differences[(first - second) % p] += 1
                # In the squared sum, all p-th roots together sum to zero.
                # The residual contribution is p. Normalizing the basis
                # vectors divides the squared sum by p², leaving 1/p.
                assert differences == [2 * p - 1] + [p - 1] * (p - 1)
                cases += 1
    return cases


def check_single_curvature_norms():
    real_cases = complex_cases = 0
    for p in (5, 7, 11, 13):
        roots = [exp(1j * tau * t / p) for t in range(p)]

        def basis_l1(values, c):
            return sum(abs(sum(value * roots[(-c*x*x - t*x) % p]
                               for x, value in enumerate(values)))
                       for t in range(p)) / sqrt(p)

        chirp = [roots[(x*x + 2*x) % p] / sqrt(p) for x in range(p)]
        samples = ([0] * p, [1] * p, [1] + [0] * (p - 1),
                   [x % 3 - 1 for x in range(p)], [v.real for v in chirp])
        for values in samples:
            norm = sqrt(sum(v * v for v in values))
            for c in range(1, p):
                lc = basis_l1(values, c)
                assert isclose(lc, basis_l1(values, -c), rel_tol=1e-10, abs_tol=1e-10)
                assert lc + 1e-10 * max(1, norm) >= p**0.25 * norm
                real_cases += 1
        # A unit complex basis vector has just one coefficient in its own
        # basis, and equal coefficient magnitudes in the opposite curvature.
        lc = basis_l1(chirp, 1)
        assert isclose(lc, 1, rel_tol=1e-10) and lc < p**0.25
        assert isclose(basis_l1(chirp, -1), sqrt(p), rel_tol=1e-10)
        complex_cases += 1
    return real_cases, complex_cases


def check_interval_rows():
    # Three direct small-field evaluations exercise the row formula. The
    # large witness below uses the prescribed radius, bracketed by integers.
    p, n = 101, 64
    occupied = range(18, 46)
    a = Fraction(len(occupied), n)
    u = [int(x in occupied) - a for x in range(n)]
    for radius in (1, 2, 3):
        for v in range(occupied.start + 3*radius, occupied.stop - 3*radius):
            row = 0
            for step in range(1, p):
                weight = Fraction(max(0, radius + 1 - min(step, p-step)), radius+1)
                for j in range(4):
                    sites = [(v + (i-j)*step) % p for i in range(4)]
                    if all(x < n for x in sites):
                        pairs = combinations((sites[i] for i in range(4) if i != j), 2)
                        row += weight * sum(u[x]*u[y] for x, y in pairs) / p
            assert row == 12*(1-a)**2 * radius / p


def mersenne_prime(exponent):
    # Lucas-Lehmer is an exact primality test for M_q with prime exponent q.
    assert all(exponent % d for d in range(2, isqrt(exponent) + 1))
    p = (1 << exponent) - 1
    residue = 4
    for _ in range(exponent - 2):
        residue = (residue*residue - 2) % p
    assert residue == 0
    return p


def check_large_witness():
    p = mersenne_prime(2203)
    n = p // 4
    k = n // 1536
    w, a = Fraction(n, p), Fraction(k, n)
    # 1400 < log p < 1600 by 2/3 < log 2 < 7/10. The proof note gives
    # elementary bounds for T5. Check the remaining rational inequalities.
    assert n * 5 > p and a >= Fraction(1, 2*(1400-2)) and a <= Fraction(4, 5)
    radius_min = a*a*n // (48*1600)
    radius_max = a*a*n // (48*1400)
    interior = k - 6*radius_max
    assert radius_min >= 1 and interior > 0
    row_min = 12*(1-a)**2 * radius_min / p
    xi_squared_lower = (w/2)**2 * interior * row_min**2
    assert xi_squared_lower > 10**600 * a**4


def check_ap_free_shell():
    # Use the pigeonhole lower bound for the size of the largest squared-norm
    # shell. Its actual count is not required by the certificate.
    p = mersenne_prime(3217)
    base, digits, dimension = 2**30, 2**28, 107
    n = base**dimension
    w = Fraction(n, p)
    shell_count = dimension * (digits-1)**2 + 1
    a_min = Fraction(digits**dimension, shell_count*n)
    assert n == 2**3210 and 127*n < p < 128*n
    t = (2*p + base) // (2*base)
    assert 2*abs(base*t-p) <= base
    assert Fraction(7, 10) - 8*w > Fraction(1, 2)
    assert 3*(digits-1) < base
    max_member = (digits-1) * (n-1) // (base-1)
    assert 4*max_member < n
    assert a_min > Fraction(1, 2**277) > Fraction(1, 2**280)
    assert 4*digits**dimension < n
    # 2100 < log p < 2300. 128*48*2300 < 2^24 gives T5 since
    # log(2) < 7/10, so log(128*48*2300) < 17 < log(p)/100.
    assert 3216*Fraction(2,3) > 2100 and 3217*Fraction(7,10) < 2300
    assert 128*48*2300 < 2**24 and 24*Fraction(7,10) < 17
    radius_lower = a_min*a_min*n // (48*2300)
    radius_upper = n // (48*2100)
    empty_interior = 3*n//4 - 6*radius_upper
    assert radius_lower >= 1 and empty_interior >= n//2
    # Divide the row value 12*a²*H/p by a² before squaring.
    ratio_squared_lower = (w/2)**2 * empty_interior * Fraction(12*radius_lower, p)**2
    assert ratio_squared_lower > 10**600


def check_small_shell():
    base, dim, p = 7, 4, 10007
    assert all(p % d for d in range(2, isqrt(p)+1))
    n = base**dim
    occupied = {sum(z*base**i for i,z in enumerate(vector))
                for vector in product((0, 1), repeat=dim) if sum(vector) == 2}
    assert len(occupied) == 6 and 3*n < p
    for x in occupied:
        for z in occupied - {x}:
            for m in (2, 3):
                for ell in range(1, m):
                    assert ((ell*x+(m-ell)*z)*pow(m, -1, p)) % p not in occupied
    a = Fraction(len(occupied), n)
    # The small analogue checks the actual lift for three chosen radii. The
    # large example above brackets its density-prescribed radius exactly.
    for radius in (1, 2, 5):
        for v in (n//2, n-1-3*radius):
            row = 0
            for h in range(-radius, radius+1):
                if h == 0:
                    continue
                tent = Fraction(radius+1-abs(h), radius+1)
                for j in range(4):
                    rest = [(v+(i-j)*h) % p for i in range(4) if i != j]
                    assert all(y < n for y in rest)
                    vals = [int(y in occupied)-a for y in rest]
                    row += tent * sum(x*y for x,y in combinations(vals, 2)) / p
            assert row == 12*a*a*radius/p


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print(f'Exact second/fourth moment checks: {check_moments()} integer vectors')
    print(f'Exact Gauss overlap difference histograms: {check_gauss_overlaps()} polynomials')
    real_cases, complex_cases = check_single_curvature_norms()
    print(f'Numerical basis norm checks: {real_cases} real vector/curvature pairs and '
          f'{complex_cases} complex chirp exceptions (tolerance 1e-10)')
    check_interval_rows()
    print('Exact interval interior rows passed for three radii at p=101')
    check_large_witness()
    print('M_2203 primality, prescribed-radius brackets and Xi/a^2 > 10^300 passed')
    check_small_shell()
    check_ap_free_shell()
    print('AP-free zero-completion shell: small rows and exact M_3217 certificate Xi/a² > 10^300 passed')
