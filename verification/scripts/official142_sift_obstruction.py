"""Exact finite checks for coset concentration, the progression-free example and (U23)."""

from fractions import Fraction
from itertools import product
import json


def mean(values):
    return sum(values, Fraction()) / len(values)


def correlations(values):
    n = len(values)
    return [mean([v * values[(x+h) % n] for x, v in enumerate(values)])
            for h in range(n)]


def quotient_moments():
    checked = 0
    for t in (3, 5, 7, 21, 41, 101):
        q = t*t
        light = Fraction(t, t+1)
        heavy = Fraction(t)
        assert (heavy+(q-1)*light)/q == 1
        inside = (heavy**2+(q-1)*light**2)/q
        outside = (2*heavy*light+(q-2)*light**2)/q
        assert inside == Fraction(2*t, t+1)
        assert outside == 1-Fraction(1, (t+1)**2)
        assert (Fraction(999, 1000)*heavy)**3/q >= Fraction(99, 100)*t
        if t <= 7:
            calc = correlations([heavy]+[light]*(q-1))
            assert calc[0] == inside and calc[1:] == [outside]*(q-1)
        checked += 1
    return checked


def random_site_expectations():
    """Integrate over all indicators on Z/9 with three unequal fiber means."""
    q, n = 3, 9
    p = [Fraction(3, 5), Fraction(1, 4), Fraction(1, 4)]
    expected = [Fraction() for _ in range(n)]
    mass = Fraction()
    for sites in product((0, 1), repeat=n):
        probability = Fraction(1)
        for i, bit in enumerate(sites):
            probability *= p[i % q] if bit else 1-p[i % q]
        mass += probability
        for i, value in enumerate(correlations(sites)):
            expected[i] += probability * value
    coset_corr = correlations(p)
    assert mass == 1 and expected[0] == mean(p)
    for i in range(1, n):
        assert expected[i] == coset_corr[i % q]
    return 2**n


def progression_free_cosets():
    # E is the two-digit ternary example, translated and doubled in the host.
    small = (0, 1, 3, 4)
    population = 0
    for q in (3, 5, 7):
        n = q*11
        for center in (0, 1, 4):
            for scale in (1, 2):
                occupied = {(scale*(q*x-center)) % n for x in small}
                assert all((2*y-x) % n not in occupied
                           for x in occupied for y in occupied if x != y)
                phi = [int(x in occupied) for x in range(n)]
                d = mean(phi)
                z = [value/d**2 for value in correlations(phi)]
                assert mean(z) == 1 and all(not z[h] for h in range(n) if h % q)
                for order in (2, 3):
                    assert mean([value**order for value in z]) >= q**(order-1)
                for target in ((0,), (0, q), (1, 1+q, 1+2*q), (1, q, 2*q, 4*q)):
                    weights = [Fraction(sum(y % q == j for y in target), len(target))
                               for j in range(q)]
                    assert sum(w*w for w in weights) <= max(weights)
                    hit = mean([int((y-y2) % q == 0) for y in target for y2 in target])
                    assert sum(w*w for w in weights) == hit
                    smoothed = [mean([phi[(x-y) % n] for y in target]) for x in range(n)]
                    means = [mean(smoothed[j::q]) for j in range(q)]
                    assert max(means) == q*d*max(weights)
                    assert mean([p**3 for p in smoothed]) >= q**2*d**3*max(weights)**3
                    population += 1
    return population


if __name__ == "__main__":
    print(json.dumps({"quotient_parameter_sets": quotient_moments(),
                      "enumerated_Boolean_realizations": random_site_expectations(),
                      "AP_free_smoothing_examples": progression_free_cosets()}, indent=2))
