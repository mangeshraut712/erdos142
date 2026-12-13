"""Finite checks for the localized midpoint count and boundary variation."""
from cmath import exp
from collections import Counter
from fractions import Fraction
import json
from math import pi, sin, sqrt
from random import Random


def independent_set(n, rng):
    sites = list(range(n))
    rng.shuffle(sites)
    retained = set()
    for x in sites:
        if any(y != x and (2*x - y in retained or 2*y - x in retained)
               for y in retained):
            continue
        retained.add(x)
    assert all(x + 2*d not in retained for x in retained for d in range(1, n)
               if x + d in retained)
    return retained


def interval(radius):
    return range(-radius, radius + 1)


def check_local_moments():
    rng = Random(142032)
    means = center_bounds = products = diagonals = correlations = 0
    phase_weights = variations = local_caps = smoothings = 0
    for n in (47, 62, 73, 97):
        roots = [exp(-2j*pi*x/n) for x in range(n)]
        for trial in range(2):
            sites = independent_set(n, rng)
            a = Fraction(len(sites), n)
            for big, long, short in ((3, 1, 1), (4, 2, 2), (5, 3, 3)):
                B, V, W = interval(big), interval(long), interval(short)
                count = Counter(v + w for v in V for w in W)
                support = list(sorted(count))
                pairs = len(V)*len(W)
                assert sum(count.values()) == pairs
                I = lambda u: int(u % n in sites)
                x = [Fraction(sum(I(z + 2*s) for s in B), len(B)) for z in range(n)]
                y = [Fraction(sum(I(z + s) for s in B), len(B)) for z in range(n)]
                b = [Fraction(sum(count[h]*I(z + 2*h) for h in support), pairs) for z in range(n)]
                assert sum(x) == sum(y) == sum(b) == n*a
                means += 3
                U = max(max(x), max(y), max(b))
                for gap in (a/2, a):
                    bad_density = {z for z in range(n) if min(x[z], y[z]) < a - gap}
                    assert len(bad_density)/n <= float(2*(U - a)/(U - a + gap)) + 1e-14
                    good = [z for z in range(4*big, n - 4*big) if z not in bad_density]
                    if good:
                        discarded = n - len(good)
                        assert max(b[z] for z in good) >= a - (U - a)*discarded/len(good)
                        center_bounds += 1
                for z in (4*big, n//2, n - 4*big - 1):
                    f = {s % n for s in B if I(z + 2*s)}
                    g = {s % n for s in B if I(z + s)}
                    T = {h: sum((s + h) % n in g for s in f) for h in support}
                    lhs = sum(count[h]*T[h] for h in support)
                    rhs = sum(sum((s - v) % n in f for v in V)*sum((s - w) % n in g for w in W)
                              for s in range(n))
                    assert lhs == rhs
                    products += 1
                    diagonal = sum(count[h]*I(z + 2*h)*T[h] for h in support)
                    assert diagonal <= pairs
                    diagonals += 1
                    p = {h: count[h]/pairs for h in support}
                    local = {h: I(z + 2*h) for h in support}
                    bmean = float(b[z])
                    coeff = [sum(p[h]*(local[h] - bmean)*roots[t*h % n] for h in support)
                             for t in range(n)]
                    pairing = abs(sum(p[h]*(local[h] - bmean)*T[h]/n for h in support))
                    assert pairing <= max(abs(c) for c in coeff)*sqrt(len(f)*len(g))/n + 1e-12
                    correlations += 1
                    for t in {1, n//3, max(range(1, n), key=lambda t: abs(coeff[t]))}:
                        char = lambda h: roots[(t*h) % n]
                        mean = sum(p[h]*char(h) for h in support)
                        radius = max(abs(char(h) - mean) for h in support)
                        phase = coeff[t].conjugate()/abs(coeff[t]) if abs(coeff[t]) > 1e-12 else 1
                        F = lambda h: radius + (phase*(char(h) - mean)).real
                        weight = {h: p[h]*F(h) for h in support}
                        assert min(weight.values()) >= -1e-14
                        assert abs(sum(weight.values()) - radius) < 1e-12
                        observed = sum(weight[h]*local[h] for h in support)
                        assert abs(observed - radius*bmean - abs(coeff[t])) < 1e-12
                        phase_weights += 1
                        for d in (1, 2, 4, 7):
                            variation = sum(abs(weight.get(h, 0) - weight.get(h-d, 0))
                                            for h in range(support[0], support[-1] + d + 1))
                            omega = min(t*d % n, -t*d % n)/n
                            assert variation <= 8*d/len(V) + 2*pi*omega + 1e-12
                            variations += 1
                            for cutoff, alpha in ((1, 2/3), (2, 2/3), (3, 1/2), (4, 4/9)):
                                assert observed <= alpha*(radius + cutoff*variation/2) + 1e-12
                                local_caps += 1
                        for sample in ((0,), (-2, 0, 2), (-3, -1, 1, 3)):
                            P = {h: sum(I(z + 2*(h + v)) for v in sample)/len(sample) for h in support}
                            Pmean = sum(p[h]*P[h] for h in support)
                            centered = sum(p[h]*P[h]*(char(h) - mean) for h in support)
                            assert abs(centered) <= (max(P.values()) - Pmean)*radius + 1e-12
                            smoothings += 1
    return {'center_mean_identities': means, 'common_center_bounds': center_bounds,
            'local_kernel_products': products, 'diagonal_counts': diagonals,
            'fourier_correlation_bounds': correlations, 'centered_phase_weights': phase_weights,
            'shift_variation_bounds': variations, 'finite_weighted_caps': local_caps,
            'child_smoothing_bounds': smoothings}


def check_spectral_split():
    geometric = inexpensive = expensive = translations = terminal = 0
    for radius in (2, 7, 15, 41):
        V = interval(radius)
        count = Counter(v + w for v in V for w in V)
        for idx in range(1, 101):
            theta = Fraction(idx, 211)
            angle = float(theta)
            average = sum(exp(2j*pi*angle*v) for v in V)/len(V)
            Khat = sum(amount*exp(2j*pi*angle*h) for h, amount in count.items())/len(V)**2
            assert abs(Khat - average**2) < 1e-12
            assert abs(Khat) <= min(1, (2*len(V)*angle)**(-2)) + 1e-12
            geometric += 1
            eta = 0.125
            if abs(Khat) > eta:
                assert abs(average) >= eta
                inexpensive += 1
            else:
                assert 1/(1 + abs(Khat)) > 1 - 2*eta
                expensive += 1
            for shift in (1, 2, 5):
                l1 = len(set(V) ^ {x + shift for x in V})/len(V)
                assert abs(exp(2j*pi*angle*shift) - 1)*abs(average) <= l1 + 1e-12
                translations += 1
    for target in range(1, 8):
        stack = [(0, 0, 0)]
        while stack:
            steps, frequencies, half_units = stack.pop()
            if steps == 2*target or frequencies == target:
                assert frequencies + 1 <= target + 1
                assert half_units >= 2*target
                terminal += 1
            else:
                stack.extend([(steps+1, frequencies+1, half_units+2),
                              (steps+1, frequencies, half_units+1)])
    assert inexpensive and expensive
    return {'triangular_fourier_bounds': geometric, 'large_spectrum_cases': inexpensive,
            'small_spectrum_cases': expensive, 'translation_fourier_bounds': translations,
            'terminal_rank_and_gain_paths': terminal}


def check_refined_block_cap():
    rng = Random(142033)
    blocks = integrated = 0
    for m in (8, 9, 10, 11, 12):
        edges = [(1 << x) | (1 << (x+h)) | (1 << (x+2*h))
                 for h in range(1, m) for x in range(m - 2*h)]
        maximum = max(mask.bit_count() for mask in range(1 << m)
                      if all(mask & edge != edge for edge in edges))
        beta = Fraction(maximum, m)
        for n in (31, 57):
            sites = independent_set(n, rng)
            for d, alpha in ((1, Fraction(2, 3)), (2, Fraction(2, 3)), (3, Fraction(1, 2))):
                if beta > alpha:
                    continue
                defect = (alpha - beta)*m + alpha*d
                for x in range(n):
                    for end in range(x + 1, n + 1):
                        assert sum(y in sites for y in range(x, end)) <= beta*(end - x) + defect
                        blocks += 1
                for freq in (1, 2, 5):
                    # Smooth nonnegative tests, including weights that vanish at both ends.
                    w = [(n - abs(2*x - (n-1)))*(1 + sin(2*pi*freq*x/n)) for x in range(n)]
                    variation = (w[0] + w[-1] + sum(abs(a-b) for a, b in zip(w, w[1:])))/2
                    assert sum(w[x] for x in sites) <= float(beta)*sum(w) + float(defect)*variation + 1e-10
                    integrated += 1
    return {'refined_interval_cap_checks': blocks, 'refined_superlevel_checks': integrated}


def check_rank_localization():
    choices = containment = 0
    for modulus in (1009, 2049, 8193):
        for s in range(4):
            physical = pow(2**s, -1, modulus)
            for extra in ((), (37,), (37, 83)):
                freqs = (physical, *extra)
                for q in (3, 5, 7):
                    if q**len(freqs) > modulus:
                        continue
                    dist = lambda x: min(x % modulus, -x % modulus)
                    b = next(v for v in range(1, q**len(extra) + 1)
                             if all(q*dist(t*2**s*v) <= modulus for t in extra))
                    step = 2**s*b
                    assert dist(physical*step) == b and q*b <= modulus
                    assert all(q*dist(t*step) <= modulus for t in freqs)
                    choices += 1
                    length = 3
                    shell = max(dist(t*j*step) for t in freqs for j in range(length))
                    inner_width = modulus//32
                    for x in range(modulus):
                        if all(dist(t*x) <= inner_width for t in freqs):
                            for j in range(length):
                                assert all(dist(t*(x-j*step)) <= inner_width + shell for t in freqs)
                                containment += 1
    return {'simultaneous_step_choices': choices, 'translated_host_containments': containment}


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run finite checks without Python optimization.')
    print(json.dumps({**check_local_moments(), **check_spectral_split(), **check_refined_block_cap(),
                      **check_rank_localization()}))
