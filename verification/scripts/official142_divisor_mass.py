"""Offline tests of the divisor sampling and cyclic identities in B9--B12."""

from cmath import exp
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
import json
from math import gcd, lcm, log, pi, sin


def divisors(n):
    return [d for d in range(1, n+1) if n % d == 0]


def power_labels(n):
    """Labels and probabilities by trial division, including repeated primes."""
    remaining = n
    weights = {}
    p = 2
    while p*p <= remaining:
        power = 1
        while remaining % p == 0:
            remaining //= p
            power *= p
            weights[power] = log(p)/log(n)
        p += 1
    if remaining > 1:
        weights[remaining] = log(remaining)/log(n)
    assert abs(sum(weights.values())-1) < 1e-13
    return weights


def update(law, weights):
    result = defaultdict(float)
    for d, prob in law.items():
        for label, weight in weights.items():
            result[lcm(d, label)] += prob*weight
    assert abs(sum(result.values())-1) < 1e-12
    return result


def sampling_checks():
    growth = probabilities = positive = 0
    for n in (2**16, 3**9*7**5, 2**10*3**6*5**4, 3*5*7*11*13*17*19*23*29):
        weights = power_labels(n)
        law = {1: 1.0}
        for t in range(1, 6):
            last = law
            law = update(law, weights)
            for R in (2, 3, 5, 8):
                small_sum = sum(v for label, v in weights.items() if label < R)
                for d in last:
                    cost = sum(v for label, v in weights.items() if lcm(d, label) < R*d)
                    assert cost <= log(d)/log(n)+small_sum+1e-12
                    growth += 1
                for g in law:
                    divisible = sum(v for label, v in weights.items() if g % label == 0)
                    assert abs(divisible-log(g)/log(n)) < 1e-12
                    probability = sum(v for d, v in law.items() if g % d == 0 and d >= R**t)
                    lower = max(0, divisible-t*log(R)/log(n)-small_sum)**t
                    assert probability+1e-12 >= lower
                    probabilities += 1
                    positive += int(lower > 0)
    assert positive > 100
    return {"lcm_growth_bounds": growth, "lcm_probability_bounds": probabilities,
            "positive_probability_lower_bounds": positive}


@lru_cache(None)
def ordinary_maximum(n):
    forbidden = [(1 << x) | (1 << (x+h)) | (1 << (x+2*h))
                 for h in range(1, (n+1)//2) for x in range(n-2*h)]
    return max(mask.bit_count() for mask in range(1 << n)
               if all((mask & edge) != edge for edge in forbidden))


def cyclic_sets(n):
    # For even periods h=n/2 gives a two-element forbidden mask.
    edges = {(1 << x) | (1 << ((x+h) % n)) | (1 << ((x+2*h) % n))
             for x in range(n) for h in range(1, n)}
    for mask in range(1, 1 << n):
        if all((mask & edge) != edge for edge in edges):
            yield [i for i in range(n) if mask & (1 << i)]


def spectral_checks():
    projections = average_checks = words = pairings = even_nonzero = 0
    conditional_max = strongly_retained = small_primes = 0
    for n in range(2, 15):
        divs = divisors(n)
        roots = [exp(-2j*pi*s/n) for s in range(n)]
        labels = power_labels(n)
        law = update(update({1: 1.0}, labels), labels)
        for points in cyclic_sets(n):
            m, a = len(points), Q(len(points), n)
            coeff = [sum(roots[(s*x) % n] for x in points)/n for s in range(n)]
            nu = [abs(v)**2/float(a) for v in coeff]
            assert abs(sum(nu)-1) < 1e-12
            words += 1
            mass = {}
            for d in divs:
                # A coset of the order-d subgroup has one residue modulo n/d.
                counts = Counter(x % (n//d) for x in points)
                actual = Q(sum(c*c for c in counts.values()), m*d)
                mass[d] = actual
                assert actual <= Q(ordinary_maximum(d), d)
                assert abs(float(actual)-sum(nu[::d])) < 1e-12
                for s in range(d, n, d):
                    assert float(a)+abs(coeff[s]) <= max(counts.values())/d+1e-12
                projections += 1
            for threshold in (2, 4, 9):
                sum_d = sum(p*float(mass[d]) for d, p in law.items() if d >= threshold)
                sum_s = sum(nu[s]*sum(p for d, p in law.items()
                                     if d >= threshold and gcd(s, n) % d == 0)
                            for s in range(n))
                assert abs(sum_d-sum_s) < 1e-12
                average_checks += 1
            cubic = sum(coeff[s]**2*coeff[-2*s % n] for s in range(n))
            assert abs(cubic-float(a)/n) < 1e-12
            middle = [s for s in range(n) if 2*s % n]
            nonconstant = sum(nu[s]*abs(coeff[-2*s % n]) for s in middle)
            correction = 0
            if n % 2 == 0:
                assert abs(coeff[n//2].imag) < 1e-12
                correction = abs(coeff[n//2])**2
                even_nonzero += int(correction > 1e-12)
            assert nonconstant+1e-12 >= float(a)**2+correction-1/n
            pairings += 1
            for threshold in divs:
                selected = [s for s in middle if gcd(2*s, n) >= threshold]
                if not selected:
                    continue
                assert all(gcd(s, n)*2 >= threshold for s in selected)
                outside = max((abs(coeff[-2*s % n]) for s in middle if s not in selected),
                              default=0.0)
                inside = max(abs(coeff[-2*s % n]) for s in selected)
                contribution = sum(nu[s] for s in selected)*inside
                assert contribution+outside+1e-12 >= float(a)**2+correction-1/n
                conditional_max += 1
            for u in range(1, n):
                q = n//gcd(u, n)
                length = q//2
                ratio = sin(pi*length/q)/(length*sin(pi/q))
                assert ratio+1e-12 >= 2/pi and 3*length >= q
                h = next(x for x in range(1, n) if gcd(x, n) == 1 and (u*x) % n == n//q)
                retained = abs(sum(roots[(u*h*j) % n] for j in range(length)))/length
                assert abs(retained-ratio) < 1e-12
                count = max(sum((x+h*j) % n in points for j in range(length))
                            for x in range(n))
                assert count <= ordinary_maximum(length)
                assert float(a)+ratio*abs(coeff[u]) <= count/length+1e-12
                strongly_retained += 1
            for D in range(1, n):
                for p in labels:
                    if p <= D or any(p % j == 0 for j in range(2, p)):
                        continue
                    assert all(q >= p or n//q > D for q in divs)
                    small_primes += 1
    assert even_nonzero
    return {"cyclic_words": words, "divisor_projections": projections,
            "independent_sampling_identities": average_checks,
            "weighted_midpoint_pairings": pairings, "positive_even_corrections": even_nonzero,
            "conditional_coefficient_bounds": conditional_max,
            "half_order_smoothing_bounds": strongly_retained,
            "prime_divisor_alternatives": small_primes}


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run these checks without Python optimization.")
    print(json.dumps({**sampling_checks(), **spectral_checks()}, sort_keys=True))
