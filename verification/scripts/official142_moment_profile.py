"""Small finite checks for the moment-profile construction (U58) onward.

The asymptotic estimates are proved in the manuscript. Some tests use smaller
analogues, chosen to exercise a specified identity without storing the groups
from the asymptotic construction.
"""

from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction as F
from itertools import product
from math import comb, isqrt, prod
import json


def multiply(a, b, modulus=None):
    """Multiply Laurent polynomials, optionally reducing on a cyclic group."""
    result = Counter()
    for i, x in a.items():
        for j, y in b.items():
            k = i+j
            result[k if modulus is None else k % modulus] += x*y
    return {i: c for i, c in result.items() if c}


def one_coordinate(denominator, steps):
    """Constant terms of powers of 4d^2 u for epsilon = 1/d."""
    poly = {0: 1}
    values = [1]
    u = {0: 4*denominator**2, 1: 1, -1: 1, 2: 1, -2: 1}
    for _ in range(steps):
        poly = multiply(poly, u)
        values.append(poly[0])
    return values


def riesz_checks():
    checked = 0
    for base, m, last in ((17, 2, 7), (11, 3, 4)):
        modulus = base**m
        for d in (4, 7):
            # H is scaled by (2d)^m. Expand finite Fourier polynomials on
            # the whole cyclic group before testing any factorization.
            H = {0: 1}
            for j in range(m):
                t = base**j
                H = multiply(H, {0: 2*d, t: 1, -t: 1, 2*t: -1, -2*t: -1}, modulus)
            assert H[0] == (2*d)**m and len(H) == 5**m
            triples = sum(c*c*H.get((-2*x) % modulus, 0) for x, c in H.items())
            assert triples == ((2*d)**3-2)**m
            square = multiply(H, H, modulus)
            fourth = sum(c*c for c in square.values())
            assert F(fourth, (2*d)**(4*m)) <= (1+F(30, d*d))**m
            corr = {x: c*c for x, c in H.items()}
            single = one_coordinate(d, last)
            powers = {0: 1}
            for q in range(1, last+1):
                powers = multiply(powers, corr, modulus)
                assert powers[0] == single[q]**m
                checked += 1
    return checked


def tilted_checks():
    """Compute the exact tilted variance and inspect both linear regimes.

    The illustrative power m scales the predicted crossing to order 64.
    This is a finite illustration of the expansion, not the asymptotic m.
    """
    checked = 0
    for d in (64, 128):
        scale = 4*d*d
        powers = one_coordinate(d, 161)
        sigma2 = F(1, 4*d**4)
        m = d**4//16
        assert m*sigma2 == F(1, 64)
        with localcontext() as ctx:
            ctx.prec = 55
            previous = Decimal(1)
            for q in range(1, 161):
                low, middle, high = powers[q-1:q+2]
                variance = F(low*high-middle**2, scale**2*low**2)
                increment = F(low*high-middle**2, middle**2)
                assert abs(variance/sigma2-1) < F(8*q, d*d)
                assert abs(increment/sigma2-1) < F(8*q, d*d)
                b = (Decimal(high)/Decimal(scale*middle))**m
                pred = Decimal(q)/64
                test = q*(1-previous/b)
                assert abs(b.ln()-pred) < Decimal("0.04")
                assert abs(test-pred) < Decimal("0.04")
                assert b-q*(b-previous) <= Decimal("1.01")
                if q >= 120:
                    assert b-q*(b-previous) < -b/2
                checked += 1
                previous = b
    return checked


def shift_polynomial(weights, s, modulus=None):
    """Fourier polynomial of E_x product_j H(x+y_j), setting y_s=0."""
    result = {}
    for shifts in product(weights, repeat=s-1):
        tail = -sum(shifts)
        if modulus:
            tail %= modulus
        if tail in weights:
            result[shifts] = weights[tail]*prod(weights[i] for i in shifts)
    return result


def kernel_moments(weights, s, last):
    """Constant terms using a carry-free encoding of the s-1 coordinates."""
    terms = shift_polynomial(weights, s)
    base = 4*last+1
    encoded = {sum(t*base**j for j, t in enumerate(key)): v
               for key, v in terms.items()}
    assert len(terms) == len(encoded)
    result = [1]
    power = {0: 1}
    while len(result) <= last:
        previous = power
        power = multiply(encoded, previous)
        # Each polynomial is even. Form the odd moment from two adjacent
        # powers and the even moment from a square.
        result.append(sum(x*power.get(-key, 0) for key, x in previous.items()))
        result.append(sum(x*x for x in power.values()))
    return result[:last+1]


def auxiliary_checks():
    """Test exact s-point factorization and a complete auxiliary window."""
    tested = 0
    for s in (2, 3, 4):
        modulus, base = 17**2, 17
        w = {-2: -1, -1: 1, 0: 14, 1: 1, 2: -1}
        H = multiply(w, {k*base: v for k, v in w.items()}, modulus)
        full = shift_polynomial(H, s, modulus)
        single = kernel_moments(w, s, 2)
        assert full[(0,)*(s-1)] == single[1]**2
        assert sum(a*a for a in full.values()) == single[2]**2

        # Illustrative value of log n in the auxiliary multiplicity.
        Q, ell = 9, 128
        d = isqrt(Q)
        assert d*d == Q
        table = kernel_moments({-2: -1, -1: 1, 0: 2*d, 1: 1, 2: -1},
                               s, 2*Q+1)
        assert table[1] == (2*d)**s
        variance = F(table[2], table[1]**2)-1
        pair_term = F(comb(s, 2), 4*d**4)
        assert pair_term <= variance <= pair_term*(1+F(2*s, d*d))
        if s > 2:
            assert variance > pair_term
        # Illustrative absolute multiplier for a tiny Q. Use Bernoulli's
        # inequality instead of forming the full high power.
        copies = Q*ell
        for q in range(Q, 2*Q+1):
            delta = F(table[q-1]*table[q+1], table[q]**2)-1
            assert delta >= pair_term/10
            assert q*(copies*delta)/(1+copies*delta) > 2
            tested += 1
    return tested


def conditional_checks():
    """Test mixed coefficients and weighted variances against arbitrary priors.

    On the six equally spaced phases, the single-coordinate trigonometric
    factors scaled by d are integers, and the powers at frequency 1 and -1
    can be read off from a real cosine table. The priors need not be uniform.
    """
    count = 0
    cos_twice = (2, 1, -1, -2, -1, 1)
    for d in (3, 5, 17):
        a = [d+v for v in (0, 1, 0, -2, 0, 1)]
        for prior in ((1, 0, 0, 0, 0, 0), (1,)*6, (3, 1, 4, 1, 5, 9),
                      tuple(a[j]**7 * a[(j+2)%6]**8 for j in range(6))):
            values = [sum(prior[k]*a[(k+i)%6]*a[(k+j)%6] for k in range(6))
                      for i, j in product(range(6), repeat=2)]
            unit = d*d*sum(prior)
            assert sum(values) == 36*unit
            mixed = sum(value*cos_twice[(i-j)%6] for (i, j), value
                        in zip(product(range(6), repeat=2), values))
            assert F(mixed, 72*unit) == F(1, 4*d*d)
            for q in (1, 2, 4, 9, 16, 24):
                lo, mid, hi = (sum(z**j for z in values) for j in range(q-1, q+2))
                ratio = F(lo*hi, mid*mid)-1
                assert ratio > 0
                if q == 1:
                    assert ratio >= F(1, 8*d**4)
                count += 1
    return count


def compositions(total, parts):
    if parts == 1:
        yield (total,), 1
        return
    for j in range(total+1):
        for tail, ways in compositions(total-j, parts-1):
            yield (j, *tail), comb(total, j)*ways


def truncation_checks():
    """A small exact product-space check of the relative clipping argument.

    On Z/6 the values of 8+cos(2pi x/6)-cos(4pi x/6) are integers.
    Repeat this factor independently in 16 coordinates with shifts 0,...,s-1
    in each coordinate. Group words by their six symbol counts.
    """
    h = (8, 9, 8, 6, 8, 9)
    m = 16
    threshold = 5*8**m
    powers = [[a**i for i in range(m+1)] for a in h]
    checked = 0
    for s in (2, 3, 4):
        raw = clipped = weighted = 0
        kernel = [prod(h[(r+j) % 6] for j in range(s)) for r in range(6)]
        for profile, count in compositions(m, 6):
            values = [prod(powers[(r+j) % 6][a] for r, a in enumerate(profile))
                      for j in range(s)]
            term = count*prod(values)
            raw += term
            clipped += count*prod(min(v, threshold) for v in values)
            weighted += term*sum(values)
            checked += 1
        assert raw == sum(kernel)**m
        assert weighted == sum(sum(kernel[r]*h[(r+j) % 6] for r in range(6))**m
                               for j in range(s))
        assert 0 < (raw-clipped)*threshold <= weighted < raw*threshold
    return checked


def pivot_columns(rows):
    basis = {}
    for row in rows:
        x = list(map(F, row))
        for i, u in sorted(basis.items()):
            x = [a-x[i]*b for a, b in zip(x, u)]
        for i, v in enumerate(x):
            if v:
                basis[i] = [a/v for a in x]
                break
    return sorted(basis)


def spectrum_checks():
    """Project short frequency combinations to independent digit positions."""
    base, modulus, m = 101, 101**3, 3
    spectrum = {sum(a*base**j for j, a in enumerate(digits)) % modulus: digits
                for digits in product(range(-2, 3), repeat=m)}
    assert len(spectrum) == 5**m
    count = 0
    for generators in ((1,), (base-2,), (base**2+1,),
                       (1, base), (base**2-base, base+1), (base, 2*base)):
        depth, length = 2, 4
        span = {sum(a*b for a, b in zip(coeffs, generators)) % modulus
                for coeffs in product(range(-depth, depth+1), repeat=len(generators))}
        digits = [spectrum[u] for u in span if u in spectrum]
        pivots = pivot_columns(digits)
        dim = len(pivots)
        assert len({tuple(d[i] for i in pivots) for d in digits}) == len(digits)
        assert 4*dim*length < base
        assert 4*dim*length*sum(base**j for j in range(m)) < modulus
        assert (2*length+1)**dim <= (2*length*depth*dim+1)**len(generators)
        assert dim <= 2*len(generators)
        eps = F(1, 8)
        weight = sum((eps/2)**sum(bool(x) for x in d) for d in digits)
        assert 1 <= weight <= (1+2*eps)**dim
        count += 1
    return count


if __name__ == "__main__":
    print(json.dumps({
        "cyclic_riesz_moments": riesz_checks(),
        "tilted_variances": tilted_checks(),
        "auxiliary_kernel_orders": auxiliary_checks(),
        "clipping_profiles": truncation_checks(),
        "conditional_variances": conditional_checks(),
        "spectrum_examples": spectrum_checks(),
    }, sort_keys=True))
