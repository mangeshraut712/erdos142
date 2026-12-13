"""Finite checks for the greedy-list variant of U44--U46.

The finite model scales down the number of powers and uses the ideal
middle-coordinate statistic in U15. It tests the set inclusions, Fourier
thresholds, greedy completion, and first-coordinate support exactly.
The asymptotic error bounds for the true statistic are proved in the text.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import factorial
import json


def distance(x, p):
    return min(x % p, (-x) % p)


def window(p, radius):
    return {x for x in range(p) if distance(x*x, p) <= radius}


def moments(stats):
    for b in (7, 11, 13):
        for q in (1, 2, 3):
            for radius in (0, 1, b//3):
                E = window(b, radius)
                K = [sum(all((x+h) % b in E for h in H) for x in range(b))
                     for H in product(range(b), repeat=q)]
                overlaps = [sum((x+h) % b in E for x in E) for h in range(b)]
                assert sum(K) == b*len(E)**q
                assert sum(k*k for k in K) == b*sum(v**q for v in overlaps)
                stats['intersection_draws'] += len(K)
                # For independent H_l the expected fraction of last coordinates
                # for which H_l-b is always in E is (|E|/b)^q.
                assert sum(sum(all((h-x) % b in E for h in H)
                               for x in range(b))
                           for H in product(range(b), repeat=q)) == b*len(E)**q


def parameters(stats):
    assert F(8, 3)**5 > 64 and 5+1 < 7 < 10000 < 32000
    assert 20**2*64000 < 10**8
    for n in (1500, 10**5, 10**10, 10**20):
        for sign in (-1, 1):
            L = n - F(1, n) + sign*F(1, n*n)
            assert 1000*n-2 < 1000*L < 1000*n
            stats['rounding'] += 1
    for base in range(5, 15):
        for power in (1, 2, 3):
            for modulus in (2*base**power+1, 12*base**power, 32*base**power):
                fs = [base**i for i in range(power+1)]
                for signs in product((-1, 0, 1), repeat=len(fs)):
                    if any(signs):
                        assert sum(c*f for c, f in zip(signs, fs)) % modulus
                        stats['nonzero_signed_sums'] += 1
                for x in range(modulus):
                    d = max(distance(x*f, modulus) for f in fs)
                    assert (8*base*d <= modulus) == (x == 0)
                    stats['power_locks'] += 1


def cosine_scale():
    # Machin's formula with alternating Taylor bounds.
    def atan_inv(m):
        a = sum(F((-1)**k, (2*k+1)*m**(2*k+1)) for k in range(20))
        return a, a + F(1, 41*m**41)

    a, b = atan_inv(5)
    c, d = atan_inv(239)
    pi = F(314159265358979323846, 10**20)
    assert pi < 16*a-4*d <= 16*b-4*c < pi + F(1, 10**20)
    scale = 10**14
    assert F(4**36, factorial(36)) + F(1, 10**20) < F(1, scale)

    def cosine(t, p):
        # cos(2pi t/p) is enclosed by (z +/- 2)/scale after flooring.
        x = 2*pi*distance(t, p)/p
        z = sum((-1)**k*x**(2*k)/factorial(2*k) for k in range(18))
        return int(scale*z)

    return scale, cosine


def modulus_bounds(points, p):
    """Bounds on |E exp(2pi i k x/p)|^2 via a difference expansion."""
    scale, cosine = cosine_scale()
    table = [cosine(z, p) for z in range(p)]
    diffs = Counter((u-v) % p for u, v in product(points, repeat=2))
    denom = scale*len(points)**2
    out = []
    for k in range(p):
        total = sum(w*table[k*d % p] for d, w in diffs.items())
        tol = 2*len(points)**2
        out.append((max(0, total-tol), min(denom, total+tol)))
    return denom, out


def greedy_model(stats):
    n, p, m, b = 37, 449, 5, 101
    assert 2*n < p <= 32*n and m < 8*n
    G = list(product(range(p), range(m), range(b)))
    D = window(p, 42)
    E = [window(b, 10)] + [window(b, 1)]*(m-1)
    C = window(b, 1)
    X0 = {x for x in range(p) if 32*max(distance(x, p), distance(n*x, p)) <= p}
    center = 6
    X = {z for z in X0 if (center-z) % p in D}
    assert len(X)*p >= len(D)*len(X0) and X == {0, 12}
    anchors = (1, 7)
    H = (5, 6, 7)
    K = [{y for y in range(b) if all((y+a) % b in E[j] for a in anchors)}
         for j in range(m)]
    assert not any(all((h-z) % b in K[-j] for h in H)
                   for j in range(m) for z in range(b))

    base = {(x, j, y) for x in D for j in range(m) for y in E[j]}
    T0 = set(product(X, [0], C))
    added = {((center-x) % p, -j % m, (a+h-y) % b)
             for a, h in product(anchors, H) for x, j, y in T0}
    A = base | added
    assert base < A and {x for x, j, y in A} == D
    assert all(any((a+h-y) % b in C for a, h in product(anchors, H))
               for x, j, y in A - base)

    def selection(A):
        return {(x, j, y) for x, j, y in G
                if all((x, j, (a+y) % b) in A for a in anchors)}

    Y0, Y = selection(base), selection(A)
    assert Y0 == {(x, j, y) for x in D for j in range(m) for y in K[j]}
    assert 0 < len(Y-Y0) <= len(anchors)*len(A-base)
    assert {j for x, j, y in Y} == {0}
    # Thus for the ideal S = {middle coordinate zero}, all tuples from Y
    # have exactly the true empirical average, so every surviving shift is good.
    T = {(x, j, y) for x, j, y in G
         if all(((center-x) % p, -j % m, (h-y) % b) in Y for h in H)}
    Tb = {z for x, j, z in T}
    assert T0 < T and T == set(product(X, [0], Tb))
    assert 2*len(T)*len(G)**(len(H)-1) >= len(Y)**len(H)
    stats.update({'added': len(A-base), 'selected': len(Y),
                  'required_shifts': len(T0), 'actual_shifts': len(T)})

    # Evaluate all Fourier magnitudes of the full T. The two nontrivial
    # factors have interval bounds with integer numerators.
    dx, cx = modulus_bounds(X, p)
    db, cb = modulus_bounds(Tb, b)
    spectrum = set()
    for x, j, y in G:
        lo, hi = 4*cx[x][0]*cb[y][0], 4*cx[x][1]*cb[y][1]
        if lo >= dx*db:
            spectrum.add((x, j, y))
        else:
            assert hi < dx*db
    assert spectrum == {((-x) % p, (-j) % m, (-y) % b)
                        for x, j, y in spectrum}
    span = {(0, 0, 0)}
    start = [(1, 0, 0), (n, 0, 0), (0, 1, 0)]
    greedy = []
    for f in start + sorted(spectrum):
        if f in span:
            continue
        assert f in spectrum
        assert tuple((-a) % v for a, v in zip(f, (p, m, b))) not in span
        greedy.append(f)
        step = {((x+c*f[0]) % p, (j+c*f[1]) % m, (y+c*f[2]) % b)
                for x, j, y in span for c in (-1, 1)}
        assert (0, 0, 0) not in step
        span |= step
    assert greedy[:len(start)] == start and spectrum <= span
    assert len(start) < len(greedy) < 30
    stats.update({'spectrum_tested': len(G), 'large_spectrum': len(spectrum),
                  'greedy_size': len(greedy)})
    M = p*m*b
    J = {(x, j, y) for x, j, y in G
         if all(8*n*distance(u*x*m*b+v*j*p*b+w*y*p*m, M) <= M
                for u, v, w in greedy)}
    assert J and all(x == j == 0 for x, j, y in J)
    smoothed_support = {((x+u) % p, (j+v) % m, (y+w) % b)
                        for x, j, y in A for u, v, w in J}
    assert {x for x, j, y in smoothed_support} == D
    # All possible x coordinates in any actual R_h are covered here,
    # including every newly admitted element of Y.
    Xy = {x for x, j, y in Y}
    for h in range(1, p):
        Yh = {x for x in Xy if (x-h) % p in Xy}
        Dh = {z for z in D if (z+h) % p in D}
        for x, z in product(Yh, Dh):
            assert distance(2*h*(z+x), p) <= 4*42
            stats['support_pairs'] += 1


def main():
    stats = Counter()
    moments(stats)
    parameters(stats)
    greedy_model(stats)
    return stats


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without Python optimization')
    print(json.dumps(main(), sort_keys=True))
