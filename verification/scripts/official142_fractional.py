"""Independent finite checks of U66--U74, with no third-party dependencies.

Exact enumeration and rational enclosures check the powers throughout.
The endpoint logarithm and the cutoff inequality use high precision decimals.
"""

from collections import Counter, defaultdict
from decimal import Decimal, getcontext
from fractions import Fraction as F
from functools import cache
from itertools import product
import json

getcontext().prec = 70
SCALE = 10**22
TOL = F(1, 10**15)
COUNTS = Counter()


def dec(x):
    return Decimal(x.numerator)/Decimal(x.denominator)


@cache
def root(x, exponent):
    """Enclose x**exponent between neighboring rationals unless exact."""
    x, exponent = F(x), F(exponent)
    assert x >= 0 and exponent >= 0
    p, q = exponent.numerator, exponent.denominator
    if q == 1:
        return x**p, x**p
    y = x**p
    z = (y.numerator*SCALE**q)//y.denominator
    lo, hi = 0, 1 << ((z.bit_length()+q-1)//q)
    while hi-lo > 1:
        mid = (lo+hi)//2
        if mid**q <= z:
            lo = mid
        else:
            hi = mid
    a, b = F(lo, SCALE), F(hi, SCALE)
    assert a**q <= y < b**q
    return (a, a) if a**q == y else (a, b)


def functionals(m, q, k, law):
    """law[z] is the unnormalized bracket mass of T=z."""
    p = F(k, k+1)
    mass = sum(law.values())
    assert sum(w*z**m for z, w in law.items()) == 1
    assert sum(w*(z-1) for z, w in law.items()) >= 0
    convexity = sum(w*(z**m-1-m*(z-1)) for z, w in law.items())
    assert 0 <= convexity <= 1-mass
    lower = upper = F()
    for z, w in law.items():
        a, b = root(z, m*p)
        c = z**m + 1/p - 1
        assert c-a/p >= 0 and c-b/p <= z**m-1-m*(z-1)
        lower += w*(c-b/p)
        upper += w*(c-a/p)
    lower, upper = max(F(), q*lower), q*upper
    assert 0 <= lower <= upper and upper-lower < TOL
    if k == 1:
        assert lower <= q*convexity
    return lower, upper, max(0, 1-upper)**k, max(0, 1-lower)**k


def check_law(m, q, law, prev_ratio, projected_hi=None):
    """Check the clipping estimate U70, U71 and entropy endpoint U72."""
    assert prev_ratio <= sum(law.values()) <= 1
    e = q*(1-prev_ratio)
    endpoint = Decimal(q)*(sum(dec(m*v*z**m)*dec(z).ln()
                                for z, v in law.items() if z)-1
                           + dec(sum(law.values())))
    assert endpoint >= -Decimal('1e-60')
    if projected_hi is not None:
        assert (-endpoint).exp() <= dec(projected_hi)+Decimal('1e-55')
    for cut in (F(1), F(3, 2), F(3), F(7)):
        tail = q*sum(v*z**m for z, v in law.items() if z > cut)
        h = dec(cut).ln()
        kh = dec(F(m, m-1))+m*h
        for k in (1, 2, 3, 4):
            low, _, _, _ = functionals(m, q, k, law)
            threshold = kh*dec(e)/(k+1)+dec(tail)
            assert dec(low) <= threshold+Decimal('1e-60')
            COUNTS["tail_probability_bounds"] += 1
        if tail > F(1, 2):
            continue
        p = 1-1/(4*(1+kh*dec(e)))
        dp = Decimal(q)*(1 + (1/p-1)*dec(sum(law.values()))
                          - sum(dec(v)*dec(z)**(m*p)
                                for z, v in law.items() if z)/p)
        assert dp <= Decimal('0.75')+Decimal('1e-58')
        assert (1-dp)**(p/(1-p)) >= (-6*(1+kh*dec(e))).exp()
        COUNTS["clipped_prediction_bounds"] += 1
    COUNTS["entropy_endpoints"] += 1


def check_model(n, a, v, q, m):
    a, v, group = set(a), set(v), range(n)

    @cache
    def survivors(rows):
        return tuple(y for y in v if all((t+y) % n in a for t in rows))

    sizes = {j: sum(len(survivors(rows))**m
                    for rows in product(group, repeat=j))
             for j in (q-1, q, q+1)}
    norm = sizes[q+1]
    prev = F(sizes[q]**2, sizes[q-1]*norm)
    # Independently obtain the bracket using the first q-1 rows.
    law = Counter()
    for u in product(group, repeat=q-1):
        sy = len(survivors(u))
        if not sy:
            continue
        for t, x in product(group, repeat=2):
            lt = len(survivors(u+(t,)))
            lx = len(survivors(u+(x,)))
            if lt*lx:
                z = F(len(survivors(u+(t, x)))*sy, lt*lx)
                law[z] += F(lt*lx, sy)**m/norm
    # Enumerate the predictive law given ordered absolute anchors.
    samples = defaultdict(Counter)
    for rows in product(group, repeat=q):
        y = survivors(rows)
        for theta in product(y, repeat=m):
            for x in group:
                val = F(len(survivors(rows+(x,))), len(y))**m
                samples[theta, x][val] += 1
    assert sum(f*w for counts in samples.values() for f, w in counts.items()) == norm
    for (theta, x), counts in samples.items():
        compatible = sum(all((t+y) % n in a for y in theta) for t in group)
        assert sum(counts.values()) == compatible**q
    COUNTS["conditional_fibers"] += len(samples)

    def mean_interval(p):
        lo = hi = F()
        for counts in samples.values():
            size = sum(counts.values())
            for bound in (0, 1):
                u = sum(w*root(f, p)[bound] for f, w in counts.items())/size
                value = size*root(u, 1/p)[bound]
                if bound:
                    hi += value
                else:
                    lo += value
        assert 0 <= hi-lo < norm*TOL
        return lo/norm, hi/norm

    proj_lo, proj_hi = mean_interval(F(1, 2))
    assert proj_lo <= 1 and proj_hi >= 0
    for k in (1, 2, 3, 4):
        p = F(k, k+1)
        dp_lo, dp_hi, pi_lo, pi_hi = functionals(m, q, k, law)
        a_lo, a_hi = mean_interval(p)
        # U68 and the two Holder inequalities imply U67.
        assert 1-a_hi <= dp_hi and a_lo**k <= proj_hi
        assert pi_lo <= proj_hi and pi_hi <= proj_lo+2*TOL
        assert pi_hi-pi_lo < TOL
        if k == 1:
            assert dp_lo <= q*(1-prev)
            assert proj_hi >= 1-q*(1-prev)
        COUNTS["power_tensorizations"] += 1
    check_law(m, q, law, prev, proj_hi)
    COUNTS["finite_models"] += 1


def patterns(n):
    return ((0, 0, 1), (0, 1, n-1), (1, 0, n-1),
            (1, 1, n-1), (1, 2, (n-1)*(n-2)))


def axes(n):
    """Count every triple of lines using coordinate equality patterns."""
    size, axis = n*(n+2), 2*n+1

    def points(d, t, x):
        seen = {0, t, x}
        return [(v, 1) for v in seen]+[(-1, d-len(seen))]

    def intersection(t, x):
        return sum(c*d for i, c in points(n, t[0], x[0])
                   for j, d in points(n+2, t[1], x[1])
                   if (not i or not j) and (i == t[0] or j == t[1])
                   and (i == x[0] or j == x[1]))

    raw, total, tail = Counter(), 0, 0
    for (t1, x1, left), (t2, x2, right) in product(patterns(n), patterns(n+2)):
        t, x = (t1, t2), (x1, x2)
        kt, kx, ktx = intersection(t, t), intersection(x, x), intersection(t, x)
        z = F(ktx*axis, kt*kx)
        raw[z] += left*right*F(kt*kx, axis)**2
        total += left*right*ktx**2
        if z > 3:
            tail += left*right*ktx**2
    # Independent calculation using the difference counts for M2 and M3.
    sizes = ((1, axis), (n-1, n), (n+1, n+2), ((n-1)*(n+1), 2))
    assert sum(w for w, _ in sizes) == size
    assert sum(w*s**3 for w, s in sizes) == total
    m2 = sum(w*F(s*size, axis**2)**2 for w, s in sizes)/size
    m3 = sum(w*F(s*size, axis**2)**3 for w, s in sizes)/size
    b1, b2 = m2, m3/m2
    law = {z: mass/total for z, mass in raw.items()}
    assert sum(law.values()) == b1/b2
    check_law(2, 2, law, b1/b2)
    _, _, _, half = functionals(2, 2, 1, law)
    _, _, strong, _ = functionals(2, 2, 3, law)
    if n > 10**8:
        assert abs(8*b1/n-1) < F(1, 10**6) and abs(4*b2/n-1) < F(1, 10**6)
        assert 4*tail < total
        assert half < F(1, 10**6) and 1-2*(1-b1/b2) < F(1, 1000)
        assert strong > F(16, 100)
        assert abs(dec(strong)-(4*(Decimal(2).sqrt()-1)/3)**3) < Decimal('1e-6')
        COUNTS["strict_U74_examples"] += 1
    COUNTS["axis_families"] += 1


def main():
    for args in ((5, (0, 1), range(5), 1, 2),
                 (5, (0, 1), range(5), 2, 2),
                 (7, (0, 1, 3), range(7), 3, 2),
                 (7, (0, 1, 3, 5), (0, 1, 2, 5, 6), 2, 3),
                 (5, (0, 1, 2), range(5), 3, 4),
                 (7, (0, 2, 4), (0, 1, 6), 3, 5),
                 (9, (0, 3, 6), range(9), 2, 4),
                 (5, (0, 1, 3), (0, 1, 4), 2, 6)):
        check_model(*args)
    for n in (3, 9, 101, 10001, 10**9+1, 10**14+1):
        axes(n)
    assert COUNTS["strict_U74_examples"] == 2
    print(json.dumps(dict(COUNTS), sort_keys=True))


if __name__ == "__main__":
    main()
