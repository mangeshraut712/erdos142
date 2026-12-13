#!/usr/bin/env python3
"""Finite checks for the interleaving identities and the numerical example.

The general proofs of the interpolation and cutoff assertions are analytic.
The numerical examples below enclose the logarithm, root, and exponential
by integer arithmetic before taking any ceiling.
"""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import ceil, floor
import json


def progressions(points, k):
    for first in sorted(points):
        for second in sorted(points):
            if second > first:
                row = tuple(first+i*(second-first) for i in range(k))
                if all(z in points for z in row):
                    yield row


def all_free(k, n):
    rows = [sum(1 << j for j in row) for row in progressions(range(n), k)]
    for mask in range(1 << n):
        if not any(mask & row == row for row in rows):
            yield mask


def check_interleaving(counts):
    for k in (3, 4, 5, 6):
        r = [max(mask.bit_count() for mask in all_free(k, n)) for n in range(17)]
        for n in range(1, 9):
            for mask in all_free(k, n):
                A = {i for i in range(n) if (mask >> i) & 1}
                E = {i//2 for i in A if i % 2 == 0}
                O = {i//2 for i in A if i % 2 == 1}
                S = {e+o for e in E for o in O}
                counts["sets"] += 1
                for sign in (1, -1):
                    indices = range(-n, n) if sign == 1 else range(2*n-1)
                    repeats = 0
                    for u in indices:
                        t = 2*u+1
                        d = abs(t)-1 if sign == 1 else 2*abs(u-n+1)
                        D = max(0, 2*len(A)-r[2*n]-r[d])
                        labels = {2*a: a for a in A}
                        labels.update({t+sign*2*a: a for a in A})
                        assert len(labels) == 2*len(A)
                        if labels:
                            assert max(labels)-min(labels)+1 <= 2*n+d
                        if sign == 1:
                            marks = {t+2*a for a in A if a+u in S}
                            marks.update(2*a for a in A if a-u-1 in S)
                        else:
                            marks = {z for z, a in labels.items() if u-a in S}
                            assert len(marks) == 2*len(S & {u-a for a in A})
                        assert D <= len(marks)
                        used = set()
                        size = 0
                        for row in progressions(labels, k):
                            h = row[1]-row[0]
                            assert h % 2 == 1
                            assert row[1] in marks
                            sites = [labels[z] for z in row]
                            for i in range(k-2):
                                a, b, c = sites[i:i+3]
                                assert (a+c) % 2 == 1
                                assert c-a == (h if row[i] % 2 == 0 else sign*h)
                                if sign == -1:
                                    assert a+c+2*b == t
                                else:
                                    assert abs(a+c-2*b) == abs(t)
                            if used.isdisjoint(sites):
                                used.update(sites)
                                size += 1
                                repeats += len(set(sites[:3])) < 3
                            counts["alternating_progressions"] += 1
                        assert 2*k*size >= D
                        counts["interleavings"] += 1
                        if sign == -1 and u == n-1 and r[2*n] < 2*r[n]:
                            eps = 2-F(r[2*n], r[n])
                            # One can always choose q large enough for H=0.
                            if len(A) >= (1-eps/8)*r[n]:
                                assert len(marks) >= eps*r[n]/2
                                counts["center_tests"] += 1
                    assert repeats <= 4*len(A)**2


# Fixed-point intervals throughout the remaining checks.
SCALE = 10**72


def up(a, b):
    return (a+b-1)//b


def log_interval(n, d):
    """Enclose SCALE*log(n/d) with 1 <= n/d <= 2."""
    assert d <= n <= 2*d
    lo = SCALE*(n-d)//(n+d)
    hi = up(SCALE*(n-d), n+d)
    a, b = lo, hi
    lower = upper = 0
    for j in range(1, 180, 2):
        lower += (2*a)//j
        upper += up(2*b, j)
        a = a*lo*lo//SCALE**2
        b = up(b*hi*hi, SCALE**2)
    # z=(n-d)/(n+d) <= 1/3. The tail is at most 3*z^181/181.
    return lower, upper+up(3*b, 181)


LOG_TWO = log_interval(2, 1)


def root_floor(x, s):
    target = x*SCALE**(s-1)
    lo, hi = 0, 1 << up(target.bit_length(), s)
    while lo+1 < hi:
        mid = (lo+hi)//2
        if mid**s <= target:
            lo = mid
        else:
            hi = mid
    assert lo**s <= target < (lo+1)**s
    return lo


def exp_minus_interval(x):
    """Enclose SCALE*exp(-x/SCALE) by alternating partial sums."""
    assert 0 <= x <= SCALE
    a = b = lo = hi = SCALE
    for j in range(1, 42):
        a = a*x//(j*SCALE)
        b = up(b*x, j*SCALE)
        if j % 2:
            lo -= b
            if j < 41:
                hi -= a
        else:
            lo += a
            hi += b
    return lo, hi


T = 36
X = 1 << T


def surrogate(k, counts):
    s = (k-1).bit_length()
    denominator = 1000*k*(T+2)
    assert X//2 >= 100*k*denominator
    # X^(1-a) >= X/2 since T*a <= 1.
    assert T <= denominator
    # A shifted power schedule, so C=2 and c=a/16.
    schedule = {T+i**s for i in range(20)}

    @lru_cache(None)
    def R(n):
        assert isinstance(n, int) and n >= 0
        if n <= X:
            return n
        j = n.bit_length()-1
        assert j < T+20**s
        lo, hi = log_interval(n, 1 << j)
        low = lo*SCALE//LOG_TWO[1]
        high = up(hi*SCALE, LOG_TWO[0])
        g = sum(i < j for i in schedule)*SCALE

        def exponent(frac, round_up):
            base = (1+j-T)*SCALE+frac
            psi = root_floor(base, s)-SCALE+int(round_up)
            numerator = 16*psi+g+(frac if j in schedule else 0)
            if round_up:
                return up(numerator*LOG_TWO[1], 16*denominator*SCALE)
            return numerator*LOG_TWO[0]//(16*denominator*SCALE)

        left = exp_minus_interval(exponent(high, True))[0]
        right = exp_minus_interval(exponent(low, False))[1]
        assert left <= right and up(n*left, SCALE) == up(n*right, SCALE)
        counts["certified_ceilings"] += 1
        return up(n*left, SCALE)

    def interp(x):
        i = floor(x)
        return R(i)+(x-i)*(R(i+1)-R(i))

    grid = sorted({0, 1, 2, X//2, *(
        (1 << j)+offset for j in range(T, T+23) for offset in (-1, 0, 1))})
    for x in grid:
        assert R(x+1)-R(x) in (0, 1)
        counts["increments"] += 1
    for x, y in product(grid[1::7], grid[1::7]):
        u, v = x+F(3, 7), y+F(5, 11)
        for p, q in ((x, y), (u, v), (u, F(1, 5)), (u, F(3, 4))):
            assert interp(2*p*q) >= interp(p)*interp(q)
            counts["products"] += 1
        a = interp(u)+interp(v)
        assert interp(u+v) <= a
        counts["real_splittings"] += 1
        for m in range(1, k-1):
            h = max(u/m, v/(k-1-m))
            assert interp(u+v+h) >= a
            counts["real_packings"] += 1

    # At D=1 find the exact last n for which R(n)=n.
    lo, hi = X, 2*X
    assert R(hi) < hi
    while hi-lo > 1:
        mid = (hi+lo)//2
        if R(mid) == mid:
            lo = mid
        else:
            hi = mid
    assert R(lo) == lo and R(lo+1) == lo
    grid.append(lo)
    # Finite restrictions of the cutoff maximum. The proof in the text
    # treats the maximum over every n, including lengths outside this grid.
    previous = F(1)
    for D in (0, 1, 2, 5, X//2, X, 4*X, 64*X):
        delta = max(F(R(n), n+D) for n in grid if n)
        assert delta <= previous
        previous = delta
        if D == 1:
            assert delta == F(lo, lo+1)
        for n in grid[1:]:
            word_bound = max(R(n), ceil(n*delta))
            assert R(n) <= word_bound <= (n+D)*delta
            assert n*delta <= word_bound
            if n <= (k-1)*(D+1):
                assert delta*n <= R(n)
            counts["sampled_cutoffs"] += 1


if __name__ == "__main__":
    counts = Counter()
    check_interleaving(counts)
    for k in (3, 4, 5, 8):
        surrogate(k, counts)
    print(json.dumps(counts, sort_keys=True))
