#!/usr/bin/env python3
"""Finite arithmetic checks for INTEGER_LOCAL. All inequalities use integers or fractions."""
from fractions import Fraction as F
from math import gcd
from collections import defaultdict
from random import Random
from itertools import product
import hashlib
import json


def atan_bounds(a):
    assert a > 1
    low = sum(F((-1)**i, (2*i+1)*a**(2*i+1)) for i in range(20))
    return low, low + F(1, 41*a**41)


def machins_formula():
    # tan(4 arctan(1/5) - arctan(1/239)) = 1, with angle in (0,pi/2).
    z = F(1, 5)
    for _ in range(2):
        assert 0 < z < 1
        z = 2*z/(1-z*z)
    w = F(1, 239)
    assert (z-w)/(1+z*w) == 1
    a, b = atan_bounds(5)
    c, d = atan_bounds(239)
    lo, hi = 16*a-4*d, 16*b-4*c
    assert 3 < lo < hi < 4 and hi-lo < F(1, 10**27)
    return lo, hi


PI_LO, PI_HI = machins_formula()


def maximizers(n):
    triples = [sum(1 << (i+t*d) for t in range(3))
               for i in range(n) for d in range(1, (n-i+1)//2)]
    # Independent enumeration of length-three progressions.
    assert set(triples) == {2**i + 2**((i+j)//2) + 2**j
                            for i in range(n) for j in range(i+2, n, 2)}
    top, masks = 0, []
    for m in range(1 << n):
        if m.bit_count() < top or any(m & t == t for t in triples):
            continue
        if m.bit_count() > top:
            top, masks = m.bit_count(), []
        masks.append(tuple(i for i in range(n) if m & (1 << i)))
    return top, masks


def coefficient(a, s, x):
    # P f' = s P' f with f=P^s, 0 in a.
    assert a[0] == 0
    u = [1]
    for j in range(1, x+1):
        val = sum(((s+1)*i-j)*u[j-i] for i in a[1:] if i <= j)
        out, rem = divmod(val, j)
        assert rem == 0 and out >= 0
        u.append(out)
    return u[x]


def direct(a, s):
    p = {0: 1}
    for _ in range(s):
        nxt = defaultdict(int)
        for j, n in p.items():
            for v in a:
                nxt[j+v] += n
        p = nxt
    return p


def series_at_mean(a, s, q):
    z = sum(q**i for i in a)
    p = {i: q**i/z for i in a}
    mean = sum(i*p[i] for i in a)
    assert (s*mean).denominator == 1
    x = int(s*mean)
    var, m3, m4 = (sum(p[i]*(i-mean)**j for i in a) for j in (2, 3, 4))
    cumulant = m4 - 3*var*var
    Q = 1 + cumulant/(8*s*var**2) - 5*m3**2/(24*s*var**3)
    coeff = coefficient(a, s, x)
    tilted = F(coeff)*q**x/z**s
    square = 2*s*var*tilted**2
    # Test |Pr(Z=x)/W - Q| < 2/s^2, only in the listed fixtures.
    gap = F(2, s*s)
    assert Q > gap
    assert (Q-gap)**2 < PI_LO*square < PI_HI*square < (Q+gap)**2, (a, s, q)
    scale = 10**12
    left, right = -2*scale, 2*scale
    while left+1 < right:
        t = (left+right)//2
        if (Q+F(t, s*s*scale))**2 <= PI_LO*square:
            left = t
        else:
            right = t
    assert PI_HI*square < (Q+F(right+1, s*s*scale))**2
    return (left, right+1)


def block_check():
    # Counts, no floating point. The pair table has mass B. The extra noise has
    # mass M. The unrestricted output law q has counts / (B M).
    rng = Random(14220261214)
    checks = zeros = trials = 0
    for _ in range(300):
        n = rng.randint(2, 8)
        pi = {(x,y): rng.randrange(10) for x,y in product(range(n), repeat=2)}
        for x in range(n):
            for y in range(x):
                pi[y,x] = pi[x,y]
        b = sum(pi.values())
        assert b
        p = {y: sum(pi[x,y] for x in range(n)) for y in range(n)}
        noise = {v: rng.randrange(1, 13) for v in range(-n, n+1)}
        m = sum(noise.values())
        marginal = {v: sum(p[x]*noise.get(v-x, 0) for x in range(n))
                    for v in range(-n, 2*n)}
        assert sum(marginal.values()) == b*m
        for cut in (3, 7, 11, 12):
            u = {v: min(w, cut) for v,w in noise.items()}
            for low in (1, b, 2*b, 3*b):
                loss = (m-sum(u.values()))*b
                loss += sum(w for w in marginal.values() if w < low)
                retained = 0
                for v, q in marginal.items():
                    for y in range(n):
                        r = 0 if q < low else sum(pi[x,y]*u.get(v-x, 0) for x in range(n))
                        assert r <= p[y]*cut
                        # R <= (B*cut/low) q p after normalization.
                        assert r*low <= p[y]*cut*q
                        retained += r
                        checks += 1
                        zeros += int(r == 0)
                assert b*m-loss <= retained <= b*m
                trials += 1
    return dict(trials=trials, atoms=checks, zero_atoms=zeros)


def run():
    series = []
    sizes = []
    direct_tests = 0
    for n in range(2, 16):
        rank, sets = maximizers(n)
        sizes.append([n, rank, len(sets)])
        canonical = sorted({tuple(i-a[0] for i in a) for a in sets})
        for a in canonical:
            for s in (2, 5):
                exact = direct(a, s)
                for x in range(s*max(a)+1):
                    assert coefficient(a, s, x) == exact.get(x, 0)
                    direct_tests += 1
        # Fix two representative maximizers, including a nonsymmetric one when available.
        lattice = [a for a in canonical if gcd(*a) > 1]
        assert lattice == ([(0,2)] if n == 3 else [])
        canonical = [a for a in canonical if gcd(*a) == 1]
        asym = [a for a in canonical if a != tuple(a[-1]-i for i in a[::-1])]
        reps = sorted({canonical[0], asym[-1] if asym else canonical[-1]})
        for a in reps:
            assert gcd(*a) == 1
            for s in [rank*t for t in (40, 80, 160)]:
                series.append([list(a), s, '1', series_at_mean(a, s, F(1))])
    for a, q, d in [((0,1), F(3,2), 5), ((0,1), F(2,3), 5),
                    ((0,1,3,4), F(6,5), 341), ((0,1,3,4), F(5,6), 341)]:
        assert max(q,1/q)**(a[-1]+1) < F(8, 3)
        for s in (d*2**j for j in (0,1,2)):
            series.append([list(a), s, str(q), series_at_mean(a,s,q)])
    return {'scope': 'finite checks, no uniform constants inferred',
            'maximizers_n_rank_count': sizes, 'direct_coefficients': direct_tests,
            'excluded_in_local_test': 'n=3, {0,2} has lattice span 2',
            'mean_tests': len(series), 'series_sha256': hashlib.sha256(
                json.dumps(series, separators=(',', ':')).encode()).hexdigest(),
            'min_max_error_scaled_by_1e12_s_squared': [
                min(t[-1][0] for t in series), max(t[-1][1] for t in series)],
            'nonzero_tilts': series[-12:], 'block_comparison': block_check()}


if __name__ == '__main__':
    print(json.dumps(run(), sort_keys=True, indent=2))

