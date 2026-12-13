"""Finite checks for cyclic averaging of ordinary three-term-free words."""

from cmath import exp
from fractions import Fraction
from itertools import product
import json
from math import ceil, gcd, isqrt, pi, sin


def free_masks(n):
    edges = [(1 << x) | (1 << (x + d)) | (1 << (x + 2*d))
             for d in range(1, (n - 1)//2 + 1) for x in range(n - 2*d)]
    return (mask for mask in range(1 << n) if all(mask & edge != edge for edge in edges))


def check_wrapped_averages():
    # These periodic witnesses give rigorous lower bounds on delta_3(D).
    # The small-instance comparison below uses only those lower bounds.
    witnesses = {1: '110', 2: '110', 3: '1100', 4: '011000011'}
    density = {}
    for d, word in witnesses.items():
        assert all(any(word[(x + j*h) % len(word)] == '0' for j in range(3))
                   for x in range(len(word)) for h in range(1, d + 1))
        density[d] = Fraction(word.count('1'), len(word))

    wrap_tests = caps = smoothing = multipiece = repeated = 0
    for n in range(2, 10):
        roots = [exp(-2j*pi*x/n) for x in range(n)]
        masks = list(free_masks(n))
        spectrum = {mask: [abs(sum(roots[(t*x) % n] for x in range(n) if mask >> x & 1))/n
                           for t in range(n)] for mask in masks}
        for step in range(1, n + 1):
            end = 2*n + 2
            sampled = [[(x + j*step) % n for j in range(end)] for x in range(n)]
            kernels = [0j]*n
            for length in range(1, end + 1):
                fragments = 1 + ((length - 1)*step + n - 1)//n
                actual_max = max(1 + sum(row[j] <= row[j - 1] for j in range(1, length))
                                 for row in sampled)
                assert actual_max == fragments
                wrap_tests += 1
                multipiece += fragments > 2
                repeated += len(set(sampled[0][:length])) < length
                for t in range(n):
                    kernels[t] += roots[((length - 1)*t*step) % n]
                for mask in masks:
                    maximum = max(sum((mask >> x) & 1 for x in row[:length]) for row in sampled)
                    for d, denominator in density.items():
                        assert maximum*denominator.denominator <= (length + d*fragments)*denominator.numerator
                        caps += 1
                    mean = mask.bit_count()/n
                    for t in range(1, n):
                        assert maximum/length + 2e-12 >= mean + abs(kernels[t])/length*spectrum[mask][t]
                        smoothing += 1
    assert repeated and multipiece
    return {'wrap_counts': wrap_tests, 'multiple_boundary_cases': multipiece,
            'repeated_site_cases': repeated, 'finite_occupancy_bounds': caps,
            'coefficient_smoothing_checks': smoothing}


def check_midpoints():
    signed_counts = transforms = negative = zero = positive = small = finite = 0
    for n in (*range(1, 13), 16):
        roots = [exp(-2j*pi*x/(2*n)) for x in range(2*n)]
        for mask in free_masks(n):
            if not mask:
                continue
            sites = [x for x in range(n) if mask >> x & 1]
            count = len(sites)
            a = Fraction(count, n)
            even = sum(x % 2 == 0 for x in sites)
            pairs = even**2 + (count - even)**2
            # Scale the signed function by n so the defining triple sum is integral.
            weight = [n*((mask >> y) & 1) - count for y in range(n)]
            signed = sum(weight[(x + z)//2] for x in sites for z in sites if (x + z) % 2 == 0)
            assert signed == n*count - count*pairs
            signed_counts += 1
            negative += a*pairs < count
            zero += a*pairs == count
            positive += a*pairs > count
            if n >= 2:
                spectrum = [sum(roots[(t*x) % (2*n)] for x in sites) for t in range(2*n)]
                midpoint = [sum(weight[y]*roots[(-2*t*y) % (2*n)] for y in range(n))
                            for t in range(2*n)]
                assert max(abs(midpoint[t]) for t in (0, n)) < 1e-10
                for t in range(1, n):
                    assert abs(midpoint[t] - n*spectrum[(-2*t) % (2*n)]) < 1e-10
                triple = sum(spectrum[t]**2*midpoint[t] for t in range(2*n))/(2*n)
                assert abs(triple - signed) < 1e-9
                mass = sum(abs(spectrum[t])**2 for t in range(2*n) if t not in (0, n))/(2*n)
                assert abs(mass - float(count - Fraction(pairs, n))) < 1e-10
                peak = max(abs(spectrum[2*t])/n for t in range(1, n))
                fine = abs(a*pairs - count)/(n*count - pairs)
                coarse = (a*a/2 - Fraction(1, n))/(1 - a/2)
                assert peak + 1e-10 >= float(fine) and fine >= coarse
                transforms += 1
            for d, alpha in ((1, Fraction(2, 3)), (2, Fraction(2, 3)),
                             (3, Fraction(1, 2)), (4, Fraction(4, 9))):
                error = (2 + 22*n**(-0.25))*d/n**0.5
                upper = float(alpha)*(1 + error)
                assert float(a) <= (upper + 1/n)/(1 + upper/2) + 1e-12
                assert float(1/a - 1/alpha) + 1e-12 >= 0.5 - error/alpha - (1 + alpha/2)/(n*alpha**2)
                finite += 1
                if n <= 4:
                    assert upper >= 2
                    small += 1
    assert negative and zero and positive and small
    return {'signed_midpoint_counts': signed_counts, 'midpoint_fourier_identities': transforms,
            'negative_numerators': negative, 'zero_numerators': zero,
            'positive_numerators': positive, 'finite_density_comparisons': finite,
            'small_length_comparisons': small}


def check_superlevels():
    coarea = weighted = 0
    for n in range(2, 7):
        for w in product(range(3), repeat=n):
            for h in range(1, n + 1):
                boundary = sum(w[:h]) + sum(max(0, w[x + h] - w[x]) for x in range(n - h))
                components = 0
                for level in (0, 1):
                    components += sum(w[x] > level and (x < h or w[x - h] <= level)
                                      for x in range(n))
                assert boundary == components
                coarea += 1
    for n in range(2, 10):
        roots = [exp(-2j*pi*x/n) for x in range(n)]
        for mask in free_masks(n):
            occupied = [x for x in range(n) if (mask >> x) & 1]
            for t in range(1, n):
                coeff = sum(roots[t*x % n] for x in occupied)/n
                phase = coeff/abs(coeff) if abs(coeff) > 1e-13 else 1
                w = [1 + (phase*roots[-t*x % n]).real for x in range(n)]
                left = sum(w[x] for x in occupied)
                assert abs(left - len(occupied) - n*abs(coeff)) < 1e-11
                for h in range(1, n + 1):
                    boundary = sum(w[:h]) + sum(max(0, w[x + h] - w[x]) for x in range(n - h))
                    exterior = 2*h + n*sin(pi*min(t*h % n, -t*h % n)/n)
                    assert boundary <= exterior + 1e-11
                    # D=1,2,3,4 use the periodic witnesses checked above.
                    for d, density_num, density_den in ((1, 2, 3), (2, 2, 3), (3, 1, 2), (4, 4, 9)):
                        assert left*density_den <= density_num*(n + d*boundary) + 1e-10
                        weighted += 1
    return {'superlevel_component_identities': coarea, 'weighted_density_comparisons': weighted}


def check_step_choices():
    sharp = diamonds = integral_means = initial_values = 0
    for n in (*range(4, 162, 2), 254, 338, 512, 884, 1024, 2048):
        def distance(residue):
            return min(residue % n, -residue % n)

        freqs = range(1, n) if n <= 160 else {1, isqrt(n), n//2, n - 1}
        for freq in freqs:
            h = min(range(1, isqrt(4*n) + 1), key=lambda step: step + 2*distance(step*freq))
            assert (h + 2*distance(freq*h))**2 <= 4*n
            order = n//gcd(freq, n)
            assert distance(freq*order) == 0
            diamonds += 1
            geometric = abs(sum(exp(2j*pi*freq*x/n) for x in range(h)))
            omega = distance(freq*h)/n
            assert abs(geometric - sin(pi*omega)/sin(pi*distance(freq)/n)) < 1e-10
            assert geometric <= pi*n*omega/(2*distance(freq)) + 1e-10
            initial_values += 1
            for offset in (0, 0.17):
                discrete = sum(abs(sin(offset + 2*pi*j/order)) for j in range(order))/order
                assert abs(discrete - 2/pi) <= 2*pi/order
                integral_means += 1
    for j in range(2, 100, 2):
        n = j*(4*j + 1)
        freq = n - 2*j
        # Larger steps cannot lower the weighted minimum below 4j.
        best = min(h + 2*min(h*freq % n, -h*freq % n) for h in range(1, 4*j + 1))
        assert best == 4*j
        assert (2*j*freq - j) % n == 0
        sharp += 1
    return {'sharp_weighted_lattices': sharp, 'lattice_step_checks': diamonds,
            'initial_weight_sums': initial_values, 'shifted_sine_quadratures': integral_means}


def check_uniform_iteration():
    stages = monotonicity = 0
    for length in (1, 2, 5, 19, 512):
        for low in (Fraction(1, 9), Fraction(3, 5), Fraction(1), Fraction(11, 3)):
            for high in (low, low*2, low + 7):
                def bound(upper):
                    return (upper + Fraction(1, length))/(1 + upper/2)
                assert bound(low) <= bound(high)
                monotonicity += 1
    for d in (1, 3, 19):
        for u in (Fraction(1), Fraction(3, 2), Fraction(11, 5), Fraction(19)):
            for eps in (Fraction(1, 4), Fraction(1, 19)):
                current = d
                v = u
                for stage in range(1, 9):
                    z = eps/(32*2**stage)
                    next_n = ceil((current*(u + stage)/z)**2)
                    assert 1 <= v <= u + stage
                    assert (current*v)**2 <= z*z*next_n
                    assert v*v <= z*z*next_n
                    assert 24*z + Fraction(3, 2)*z*z <= eps/2**stage
                    v += Fraction(1, 2) - eps/2**stage
                    assert v >= u + Fraction(stage, 2) - eps
                    limit = d**(2**stage)*(1024*u/eps)**(2**(stage + 1) - 2)
                    assert next_n <= limit
                    assert sum(i*2**(stage - i) for i in range(1, stage + 1)) <= 2*(2**stage - 1)
                    current = next_n
                    stages += 1
    return {'monotone_substitutions': monotonicity, 'uniform_iteration_stages': stages}


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run finite checks without Python optimization.')
    print(json.dumps({**check_wrapped_averages(), **check_midpoints(), **check_superlevels(),
                      **check_step_choices(), **check_uniform_iteration()}))
