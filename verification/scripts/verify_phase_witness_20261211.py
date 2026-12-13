#!/usr/bin/env python3
"""Exact arithmetic for the phase witness, plus a small cyclic deletion example."""

from cmath import exp
from fractions import Fraction
from itertools import combinations, product
from math import comb, isqrt, pi


def certified_mersenne(exponent):
    assert all(exponent % divisor for divisor in range(2, isqrt(exponent) + 1))
    p = (1 << exponent) - 1
    s = 4
    for _ in range(exponent - 2):
        s = (s * s - 2) % p
    assert s == 0 and p % 3 == 1
    print(f'Prime 2^{exponent}−1: residue {s} after {exponent - 2} exact modular steps.')
    return p


def check_large_prime():
    exponent = 3217
    p = certified_mersenne(exponent)

    # 2/3 < log(2) < 2/3 + 1/36 < 7/10 by the atanh(1/3) series.
    assert Fraction(2, 3) + Fraction(1, 36) < Fraction(7, 10)
    log_lower = (exponent - 1) * Fraction(2, 3)
    log_upper = exponent * Fraction(7, 10)
    assert 48 * log_upper < 2**17
    assert 17 * Fraction(7, 10) < log_lower / 100
    # b=p^(-9/20) > 2^-1448. The constructed a exceeds b/2.
    assert p**9 < 2**(1448 * 20)
    assert 2**(1600 - 1449) * 2 * log_lower > 1
    # p^(1/10)/(192 log p) > 2^300 + 1 lower-bounds the radius argument.
    assert p > (192 * log_upper * (2**300 + 1))**10

    # The combined normalized 32nd moment is <= 2^182 p^(-19/40).
    assert Fraction(22, 100) + Fraction(1, 4) < 1
    assert p**19 > 2**(184 * 40)
    # t=b^(3/2) p^(-1/256), 100 p b^4 < t, and b/sqrt(p) < t.
    assert p > 2**(10 * 256) and p**31 > 100**256
    assert Fraction(1, 2) - Fraction(9, 40) > Fraction(1, 256)
    assert Fraction(3, 1024) < Fraction(1, 100)
    assert (Fraction(3, 1024) * 100) ** 2 < Fraction(1, 2) ** 3
    assert Fraction(1, 2) - Fraction(6, 1024) > (1 + Fraction(3, 1024)) / 3
    # For epsilon=2^-1600 the density criterion is epsilon <= 2a log p.
    # (log p) p^(-9/20) is decreasing on the whole comparison interval.
    lower_factor = 2 * (1 - Fraction(3, 1024)) * 3582 * Fraction(2, 3)
    upper_factor = 2 * (1 + Fraction(3, 1024)) * 3583 * Fraction(7, 10)
    assert lower_factor**20 > 2**(3582 * 9 - 1600 * 20)
    assert upper_factor**20 < 2**(3583 * 9 - 1600 * 20)
    print('Density, T5, radius, potential, spectral margins and fixed-epsilon endpoints pass exact rational bounds.')


def check_mixed_bounds():
    exponent = 4253
    p = certified_mersenne(exponent)
    lower = (exponent - 1) * Fraction(2, 3)
    upper = exponent * Fraction(7, 10)
    k = 3000
    assert 2 + upper < k and k < 2**12
    assert p > 2**4252
    assert 170*12 - 2126 == -86
    i, j = Fraction(3*p//4, p), Fraction(15*p//16, p)
    err = Fraction(1, 10**6)
    assert k**4 * err.denominator**2 < p
    wmin = Fraction(7, 10)
    assert wmin < i*j - err and i*j + err < Fraction(71, 100)
    assert (1-j)/j + 2*err/wmin < Fraction(68, 1000)
    assert (j-Fraction(1, 2))/j - ((1-j)/j)**2 - 6*err/wmin > Fraction(45, 100)
    assert wmin*(Fraction(1,30) - 2*err/wmin) > Fraction(1,50)
    assert 96*upper/wmin < 2**19 and 38*Fraction(7,10) < lower/100
    assert p**9 < 2**(1914*20)
    assert p > (96*4*upper*(2**400+1)/wmin)**10
    assert p**19 > 2**(184*40) and p**31 > 100**256 and p > 2**(16*256)
    assert (4*k*k/wmin)**4 < p
    rel_t = Fraction(1,2**16)
    assert Fraction(68, 1000) + 2*rel_t/wmin < Fraction(8,100)
    assert (7*rel_t*100)**2 < Fraction(92,100)**3
    assert Fraction(45,100)-4*rel_t/wmin > Fraction(2,5) * Fraction(108,100)
    print('Mixed-host mass, covariance, 170-linear-constraint exclusion, T5, radius and spectral margins pass exact rational bounds.')


def check_mixed_completion():
    cases = 0
    for p in (31, 67):
        roots = [exp(2j*pi*y/p) for y in range(p)]
        ni, nj = 3*p//4, 15*p//16
        avg = sum(z.real for z in roots[:nj])/nj
        centered = [(z.real-avg) if y < nj else 0.0 for y,z in enumerate(roots)]
        hat_i = [sum(roots[-k*x % p] for x in range(ni))/p for k in range(p)]
        hat_g = [sum(val*roots[-k*y % p] for y,val in enumerate(centered))/p for k in range(p)]
        assert abs(hat_g[0]) < 1e-12
        gauss = [sum(roots[k*x*x % p] for x in range(p))/p for k in range(p)]
        host = [x for x in range(ni) if x*x % p < nj]
        mean_g = sum(roots[x*x % p].real for x in host)/len(host)
        variance = sum((roots[x*x % p].real-mean_g)**2 for x in host)/len(host)
        covariance = sum((roots[x*x % p].real-mean_g)*roots[-x*x % p] for x in host)/len(host)
        assert abs(covariance.real-variance) < 1e-12
        for t in range(p):
            direct = sum(centered[x*x % p]*roots[t*x % p] for x in range(ni))/p
            reconstructed = sum(hat_g[k]*gauss[k]*sum(hat_i[h] * roots[-(h+t)**2 * pow(4*k,-1,p) % p]
                                for h in range(p)) for k in range(1,p))
            assert abs(reconstructed - direct) < 1e-10
            cases += 1
    print(f'{cases} small-prime mixed-cutoff Fourier reconstructions passed to tolerance 1e-10.')


def check_conditioning():
    # A small rational model of the conditional expectation algorithm.
    # One signed component, a 32nd moment, an AP term and a triple term.
    probs = tuple(map(Fraction, ('1/3', '1/4', '2/5', '1/5')))
    weights = (1, -1, 1, -1)

    def cost(bits):
        score = sum(weight * (bit - prob) for weight, bit, prob in zip(weights, bits, probs))
        return score**32 + bits[0] * bits[1] * bits[3] + bits[0] * bits[1] * bits[2] * bits[3]

    def expected(prefix):
        total = Fraction(0)
        for suffix in product((0, 1), repeat=len(probs) - len(prefix)):
            mass = Fraction(1)
            for bit, prob in zip(suffix, probs[len(prefix):]):
                mass *= prob if bit else 1 - prob
            total += mass * cost(prefix + suffix)
        return total

    prefix = ()
    while len(prefix) < len(probs):
        current = expected(prefix)
        zero, one = expected(prefix + (0,)), expected(prefix + (1,))
        prob = probs[len(prefix)]
        assert current == (1 - prob) * zero + prob * one
        prefix += (int(one < zero),)
        assert expected(prefix) <= current
    assert cost(prefix) == expected(prefix)
    # Direct verification of the centered high-moment bound used in the proof.
    d, b = 16, max(probs)
    moment = Fraction(0)
    for bits in product((0, 1), repeat=len(probs)):
        mass = Fraction(1)
        for bit, prob in zip(bits, probs):
            mass *= prob if bit else 1 - prob
        score = sum(weight * (bit - prob) for weight, bit, prob in zip(weights, bits, probs))
        moment += mass * score ** (2 * d)
    bound = sum(comb(len(probs), k) * k**(2*d) * (2*b)**k for k in range(1, len(probs)+1))
    assert moment <= bound
    print('Four exact conditional-expectation decisions and a centered moment check passed.')


def check_small_deletion():
    # The short-step cap of 2 is deliberately imposed in this small example.
    p, cap = 257, 2
    roots = [exp(2j * pi * x / p) for x in range(p)]
    state = {2, 92, 106, 108, 111, 122, 124, 136, 148, 151, 152,
             171, 191, 195, 204, 206, 229, 230, 235}
    # Add six occupied sites to the final set so both deletion stages act.
    # The input and tie-breaking are fixed and independent of floating point.
    sample = state | {3, 21, 29, 100, 104, 118}

    def hits(points):
        ap_victims, triple_victims = set(), set()
        for x in range(p):
            for h in range(1, p):
                corners = [(x + j*h) % p for j in range(4)]
                if all(y in points for y in corners):
                    ap_victims.add(min(corners))
                if min(h, p-h) <= cap:
                    for triple in combinations(corners, 3):
                        if all(y in points for y in triple):
                            triple_victims.add(min(triple))
        return ap_victims, triple_victims

    long, short = hits(sample)
    assert long and short
    result = sample - (long | short)
    assert result == state and hits(result) == (set(), set())
    a = len(result) / p
    quad = abs(sum((int(x in result) - a) * roots[x*x % p] for x in range(p))) / p
    linear = max(abs(sum(roots[t*x % p] for x in result)) / p for t in range(1, p))
    assert quad > linear + 1e-8 and quad > a/3 + 1e-8
    print(f'Small example: {len(sample)} to {len(result)} points, cap {cap}, quadratic {quad:.6f}, max linear {linear:.6f}.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    check_large_prime()
    check_mixed_bounds()
    check_mixed_completion()
    check_conditioning()
    check_small_deletion()
