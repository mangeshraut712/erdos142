#!/usr/bin/env python3
"""Check the exact localization, cyclic modeling and Bohr rounding lemmas."""

from cmath import exp
from fractions import Fraction
from itertools import combinations, product
from math import floor, pi


TRIPLES = tuple(combinations(range(4), 3))


def form(values, slots):
    n = len(values)
    i, j, k = slots
    return sum(values[(x+i*h) % n] * values[(x+j*h) % n] * values[(x+k*h) % n]
               for x in range(n) for h in range(n))


def form_on_window(p, labels, start, slots):
    # Choose the two adjacent occupied positions as independent variables.
    # Iterate explicitly over the two window points, including coincidences.
    vals = {(x + start) % p: u for x, u in enumerate(labels)}
    i = next(i for i in slots if i + 1 in slots)
    k = next(k for k in slots if k not in (i, i + 1))
    return sum(ux * uy * vals.get((x + (k-i)*(y-x)) % p, 0)
               for x, ux in vals.items() for y, uy in vals.items())


def check_window_counts():
    counts = signed = transports = 0
    for p in (67, 101):
        host = set(range(3, p-9))
        occupied = {x for x in host if (x*x+2*x) % 13 in (0, 1, 4, 5, 9)}
        residual = [len(host) * (x in occupied) - len(occupied) * (x in host) for x in range(p)]
        for radius in (1, 2):
            for slots in TRIPLES:
                span = max(slots)-min(slots)
                length = span * (radius+1)
                assert 6*length < p
                for h in range(p):
                    actual = sum(all((i*h-y) % p < length for i in slots) for y in range(p))
                    predicted = span * max(0, radius + 1 - min(h, p-h))
                    assert actual == predicted
                    counts += 1
                weighted = 0
                i, j, k = slots
                for h in range(-radius, radius+1):
                    hsum = sum(residual[(x+i*h) % p] * residual[(x+j*h) % p] * residual[(x+k*h) % p]
                               for x in range(p))
                    weighted += (radius+1-abs(h))*hsum
                chart_sum = 0
                for y in range(p):
                    labels = [residual[(y+x) % p] for x in range(length)]
                    original = form_on_window(p, labels, y, slots)
                    assert original == form_on_window(149, labels, 0, slots)
                    transports += 1
                    chart_sum += original
                assert chart_sum == span*weighted
                signed += 1
    return counts, signed, transports


def check_padding():
    q, length = 7, 3
    a = Fraction(1, 3)
    raw = (1, 0, 0)
    v0 = [x-a for x in raw]+[Fraction(0)]*(q-length)
    for slots in TRIPLES:
        expectation = Fraction(0)
        for fill in product((0, 1), repeat=q-length):
            weight = a**sum(fill) * (1-a)**(len(fill)-sum(fill))
            vals = [x-a for x in (*raw, *fill)]
            shift = sum(vals)/q
            assert form([v-shift for v in vals], slots) == form(vals, slots)-q*q*shift**3
            expectation += weight * form(vals, slots)
        correction = (q-length) * (a*(1-a)**3+(1-a)*(-a)**3)
        assert expectation == form(v0, slots)+correction
    return len(TRIPLES) * 2**(q-length)


def check_convolutions():
    q = 11
    f = [3 if x in (0, 2, 3, 6) else -2 for x in range(q)]
    auto = [sum(f[y]*f[(y+x) % q] for y in range(q)) for x in range(q)]
    count = 0
    for c, t in product(range(1, q), repeat=2):
        g = [f[c*x % q] for x in range(q)]
        h = [f[t*x % q] for x in range(q)]
        conv = [sum(g[y]*h[(x-y) % q] for y in range(q)) for x in range(q)]
        for k in (2, 4, 6):
            assert sum(v**k for v in conv) <= sum(v**k for v in auto)
            count += 1
    return count


def check_rounding():
    q, p, length = 1009, 10007, 115
    freqs = (7, 132, 400)
    nu, zeta = 1.4, 0.03
    width = max(1, floor(zeta*nu*p/(4*pi)))
    chord = lambda x: abs(1-exp(2j*pi*x))
    checks = 0
    for shift in (9, 41, 231):
        for first in range(0, length, width):
            for x in range(first, min(first+width, length)):
                true = max(chord(freq*(x-shift)/q) for freq in freqs)
                approx = max(chord(freq*(first-shift)/q + (x-first)*round(freq*p/q)/p) for freq in freqs)
                assert abs(true-approx) <= zeta*nu/2 + 1e-10
                if true <= (1-zeta)*nu:
                    assert approx <= (1-zeta/2)*nu + 1e-10
                if approx <= (1-zeta/2)*nu:
                    assert true <= nu + 1e-10
                checks += 1
    return checks


def check_product_tents():
    p = 127
    mixture_checks = component_checks = signed_checks = 0
    for radius, generators in product((7, 12), ((1,), (1, -2, 3), (1, 4, -4, 5))):
        r, max_gen = len(generators), max(map(abs, generators))
        assert 2 * radius * max_gen < p
        support = radius // max_gen

        def tent(t, h):
            return Fraction(max(0, h + 1 - abs(t)), h + 1)

        def original(h):
            result = Fraction(1)
            for gen in generators:
                residue = gen * h % p
                result *= tent(min(residue, p-residue), radius)
            return result

        profile = [original(i) for i in range(support + 3)]
        weights = [(k+1) * (profile[k]-2*profile[k+1]+profile[k+2])
                   for k in range(support + 1)]
        assert min(weights) >= 0 and sum(weights) == 1
        product_mass = sum(original(h) for h in range(p))
        assert product_mass == sum(w*(k+1) for k,w in enumerate(weights))
        assert product_mass >= Fraction(radius, 4 * sum(map(abs, generators)))
        for h in range(p):
            assert original(h) == sum(w*tent(min(h, p-h), k) for k,w in enumerate(weights))
            mixture_checks += 1

        for start, width in ((90, 43), (3, 80), (15, p)):
            host = [all((gen*x - start*(i+1)) % p < width for i,gen in enumerate(generators))
                    for x in range(p)]
            n = sum(host)
            if not n:
                continue
            changes = sum(host[x] != host[x-1] for x in range(p))
            components = max(1, changes//2)
            assert components <= sum(map(abs, generators))
            assert components * support <= r * radius
            occupied = [point and (x*x+x) % 7 < 3 for x,point in enumerate(host)]
            size = sum(occupied)
            u = [n*b-size*point for b,point in zip(occupied,host)]
            for k, wt in enumerate(weights):
                if not wt:
                    continue
                length = 3*(k+1)
                partials = sum(0 < sum(host[(y+i) % p] for i in range(length)) < length for y in range(p))
                assert partials <= 2*components*length
                component_checks += 1
            for slots in TRIPLES:
                i, j, k = slots
                hforms = [sum(u[(x+i*h)%p]*u[(x+j*h)%p]*u[(x+k*h)%p] for x in range(p))
                          for h in range(-support,support+1)]
                weighted = sum(original(h)*value for h,value in zip(range(-support,support+1),hforms))
                mixed = sum(w * sum(tent(h,rad)*value for h,value in zip(range(-support,support+1),hforms))
                            for rad,w in enumerate(weights))
                assert weighted == mixed
                signed_checks += 1
    return mixture_checks, component_checks, signed_checks


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    counts, signed, transfers = check_window_counts()
    print(f'{counts} exact window multiplicities, {signed} signed counts, {transfers} cyclic transports.')
    print(f'{check_padding()} exact padding and recentering cases.')
    print(f'{check_convolutions()} even-moment convolution comparisons.')
    print(f'{check_rounding()} chordal chart comparisons to tolerance 1e-10.')
    mixtures, crossings, signed_products = check_product_tents()
    print(f'{mixtures} exact product-tent values, {crossings} component-window bounds, {signed_products} signed mixture identities.')
