"""Offline finite tests for U29--U32. These do not assume the tail hypothesis."""

from cmath import exp
from fractions import Fraction as Q
from itertools import product
import json
from math import comb, log, pi
from random import Random


def mean(values):
    return Q(sum(values), len(values))


def translate_average(values, shifts):
    n = len(values)
    return [mean([values[(i-h) % n] for h in shifts]) for i in range(n)]


def inner(left, right):
    return mean([x*y for x, y in zip(left, right)])


def transform(values):
    n = len(values)
    roots = [exp(-2j*pi*k/n) for k in range(n)]
    return [sum(float(v)*roots[(i*k) % n] for i, v in enumerate(values))/n
            for k in range(n)]


def tilted_pairs():
    """Enumerate draws before tilting, independently of the moment formula."""
    checks = draws = 0
    for n, support in ((7, {0, 1, 3}), (9, {0, 3, 6}), (11, {0, 1, 3, 4, 8})):
        differences = [sum((v+h) % n in support for v in support) for h in range(n)]
        density = Q(len(support), n)
        levels = [Q(k, n)/density**2 for k in differences]
        for q in (2, 3):
            weights = [0]*n
            for anchors in product(range(n), repeat=q):
                y = [v for v in range(n) if all((s+v) % n in support for s in anchors)]
                for v, u in product(y, repeat=2):
                    weights[(v-u) % n] += 1
                draws += 1
            assert weights == [n*k**q for k in differences]
            for height in (Q(1), Q(3, 2), Q(3)):
                for statistic in ([int(x < height) for x in levels],
                                  [max(0, x-height) for x in levels], levels):
                    measured = sum(v*w for v, w in zip(statistic, weights))/Q(sum(weights))
                    expected = sum(v*x**q for v, x in zip(statistic, levels))/sum(x**q for x in levels)
                    assert measured == expected
                    checks += 1
    return {"anchor_draws": draws, "tilted_pair_statistics": checks}


def truncation_identities():
    rng = Random(14203207)
    pairings = shifts = energies = bounds = 0
    for n in (9, 13, 15, 21):
        for _ in range(5):
            occupied = set(rng.sample(range(n), n//3))
            phi = [int(i in occupied) for i in range(n)]
            d = mean(phi)
            y = rng.sample(range(n), n//3+1)
            T = rng.sample(range(n), 3)
            J = sorted({0, T[1], -T[1], T[2], -T[2]})
            differences = [v-u for u, v in product(T, repeat=2)]
            P = translate_average(phi, y)
            smoothed = translate_average(translate_average(P, J), J)
            error = [x-z for x, z in zip(P, smoothed)]
            assert inner(error, error) <= inner(P, P)-inner(P, smoothed)
            maximum = max(translate_average(phi, J))
            assert max(smoothed) <= maximum
            assert mean([x*x if x > 2*maximum else 0 for x in P]) <= 4*inner(error, error)
            energies += 1
            for t in (Q(1), Q(3, 2), Q(2), Q(3)):
                g = [min(Q(1), x/(t*d)) for x in P]
                F = translate_average(g, [-u for u in y])
                assert inner(phi, F) == inner(P, g)
                good_mass = mean([x*x if x <= t*d else 0 for x in P])
                assert good_mass <= t*d*inner(phi, F) <= inner(P, P)
                bounds += 1
                anchors = [rng.randrange(n) for _ in range(4)]
                for u, v in product(T, repeat=2):
                    left = translate_average(g, [u-h for h in anchors])
                    right = translate_average(g, [v-h for h in anchors])
                    assert all(left[s] == right[(s+v-u) % n] for s in range(n))
                    shifts += 1
                Pm, Fm, gm = P, F, g
                spectrum = transform(P)
                multipliers = [abs(sum(exp(-2j*pi*k*u/n) for u in T)/len(T))
                               for k in range(n)]
                for m in range(1, 4):
                    Pm = translate_average(Pm, differences)
                    Fm = translate_average(Fm, differences)
                    gm = translate_average(gm, differences)
                    Bm = inner(P, Pm)
                    assert inner(phi, Fm) == inner(P, gm)
                    assert t*d*inner(P, gm) <= Bm
                    numerical = sum(abs(c)**2*h**(2*m) for c, h in zip(spectrum, multipliers))
                    assert abs(float(Bm)-numerical) < 1e-12
                    pairings += 1
    return {"truncated_pairings": pairings, "empirical_translation_identities": shifts,
            "smoothing_error_tests": energies, "truncated_mass_bounds": bounds}


def subgroup_cases():
    """Exercise both concentration outcomes, including strict and tied levels."""
    tests = 0
    for q, size in ((3, 5), (5, 7), (7, 9)):
        n = q*size
        subgroup = list(range(0, n, q))
        phi = [int(i in subgroup) for i in range(n)]
        d = mean(phi)
        P = translate_average(phi, subgroup)
        B = q*d**2
        assert P == phi and inner(P, P) == B
        assert translate_average(translate_average(P, subgroup), subgroup) == P
        for t, s in ((1, q-1), (1, q), (q, q), (q, 2*q)):
            tail = lambda u: mean([z*z if z > u*d else 0 for z in P])
            above_t, above_s = tail(t), tail(s)
            band = mean([z*z if t*d < z <= s*d else 0 for z in P])
            assert above_t-above_s == band
            if above_s:
                assert max(P) > s*d/2
            if not above_t:
                assert max(P) >= Q(105, 100)*d
            if above_t and not above_s:
                assert band == B
            tests += 1
    return {"subgroup_threshold_tests": tests}


def empirical_tail():
    """Exact binomial tails for nontrivial finite examples of relative sampling."""
    tests = 0
    for length in (96, 160):
        for numerator in (1, 2, 4, 6, 7):
            p = Q(numerator, 8)
            for t, eps in product((2, 4, 8), (Q(1, 3), Q(1, 2))):
                bad = sum(comb(length, j)*numerator**j*(8-numerator)**(length-j)
                          for j in range(length+1)
                          if abs(Q(j, length)-p) > eps*(p+Q(1, t)))
                # e^x <= (1-x/k)^(-k) for 0<x<k, from log(1-z)<=-z.
                x = length*eps**2/(2*t)
                assert Q(bad, 8**length) <= 2*(1-x/128)**128
                tests += 1
    return {"binomial_relative_error_bounds": tests}


def numeric_margins():
    eta = Q(1, 10**6)
    eps = Q(1, 10**9)
    # Bernoulli's inequality applied in blocks of 10^6 bounds the lower tilt tail.
    assert 2**100 * eta**4 > 1
    assert 1+eta-(1-eta**4)/(1+eta) <= 3*eta
    assert (1-eta**2)/(1+eta) == 1-eta
    assert (1-eta**2-eta/2)/(1+eta) >= 1-2*eta
    assert Q(1, 4**20)*(1+12*eta) <= eta
    assert (1-5*eps)**2 >= 1-eta
    assert (1+12*eta)-(1-eta)*(1-3*eta) <= 18*eta
    ratio = ((1-eta)/(1+eta))**20
    assert ratio >= 1-40*eta
    assert ratio*(1-eta-Q(1, 1000)+2)-2 >= Q(998, 1000)
    assert (1-eta)*(Q(998, 1000)-eta) > Q(997, 1000)
    assert Q(997, 1000)*Q(106, 100)*Q(999, 1000) > Q(105, 100)
    assert Q(1, 1000)-72*eta > Q(9, 10000)
    # The uniform bound 2 exp(-50L) <= eta*d/(4t) for d>=.999a, t<=1/d.
    assert 2*Q(1, 4)**48 <= 4*eta*Q(999, 1000)**2
    costs = 0
    for gamma in (.25, .5, .75, 1):
        for L in (10, 100, 1000, 10000):
            t = L**(1-gamma)
            assert t*L**3 <= 1.00001*L**(4-gamma)
            assert L**4 <= 1.00001*L**(4-gamma)*L**gamma
            if L**gamma >= 2*log(2/.999):
                assert L**gamma+log(.999/2) >= L**gamma/2
            costs += 1
    return {"rational_margins": 13, "conditional_rank_scalings": costs}


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run these checks without Python optimization.")
    print(json.dumps({**numeric_margins(), **tilted_pairs(), **truncation_identities(),
                      **subgroup_cases(), **empirical_tail()}, sort_keys=True))
