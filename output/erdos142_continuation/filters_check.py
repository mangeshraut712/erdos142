"""Exact integer and rational checks for filters.tex. Python 3.10 or later."""
from fractions import Fraction as F
from functools import lru_cache
import json
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("Run without -O. The checks use assertions.")


def multiply(f, g):
    out = [0] * (len(f) + len(g) - 1)
    for j, b in enumerate(g):
        if b:
            for i, a in enumerate(f):
                out[i + j] += b * a
    return tuple(out)


def divide_exactly(f, g):
    assert g[0] == 1 and len(f) >= len(g)
    remainder = list(f)
    out = []
    for i in range(len(f) - len(g) + 1):
        a = remainder[i]
        out.append(a)
        for j, b in enumerate(g):
            remainder[i + j] -= a * b
    assert not any(remainder)
    return tuple(out)


def geometric_quotient(t, s):
    # (1-X^s)g=(1-X)t. Vanishing last s coefficients test divisibility.
    g = [t[0]] + [b - a for a, b in zip(t, t[1:])] + [-t[-1]]
    for i in range(s, len(g)):
        g[i] += g[i - s]
    assert not any(g[-s:])
    return tuple(g[:-s])


def check_filter(t, Q, *, expanded=False):
    assert min(t) > 0 and t[0] == t[-1] == 1
    if expanded:
        p = multiply(multiply(t, t), (1, -2, 1))
        assert sum(p) == sum(j * a for j, a in enumerate(p)) == 0
    for s in range(1, Q + 1):
        g = geometric_quotient(t, s)
        assert min(g) >= 0 and g[0] == g[-1] == 1
        if expanded:
            assert divide_exactly(t, (1,) * s) == g
            g2 = multiply(g, g)
            assert multiply(g2, (1,) + (0,) * (s - 1) + (-2,) +
                            (0,) * (s - 1) + (1,)) == p
            covered = {i + j for i, c in enumerate(g2) if c
                       for j in range(2 * s)}
            assert covered == set(range(len(p) - 1))


def small_filters():
    phis = {}
    t = (1,)
    thresholds = []
    for Q in range(2, 95):
        phi = (1,) * Q
        for r in range(2, Q):
            if Q % r == 0:
                phi = divide_exactly(phi, phis[r])
        assert len(phi) - 1 == sum(gcd(i, Q) == 1 for i in range(1, Q + 1))
        phis[Q] = phi
        t = multiply(t, phi)
        if Q == 94:
            assert t[1] == 0
            assert geometric_quotient(t, 2)[1] == -1
            break
        check_filter(t, Q, expanded=Q <= 12)
        thresholds.append(2 * len(t) + 1)
    assert thresholds[:11] == [5, 9, 13, 21, 25, 37, 45, 57, 65, 85, 93]
    for Q in range(2, 30):
        basic = (1,)
        for s in range(Q // 2 + 1, Q + 1):
            basic = multiply(basic, (1,) * s)
        check_filter(basic, Q, expanded=Q <= 10)
        low = Q // 2
        assert 2 * len(basic) + 1 == 3 + Q * (Q - 1) - low * (low - 1)
    return dict(first_Q=2, last_Q=93, thresholds=thresholds,
                failure_at_94="coefficient of X in T/[2] is -1",
                geometric_products=28)


@lru_cache(None)
def gaussian(m, a):
    if a == 0 or a == m:
        return (1,)
    excl, incl = gaussian(m - 1, a), gaussian(m - 1, a - 1)
    work = [0] * (a * (m - a) + 1)
    for i, x in enumerate(excl):
        work[i] += x
    for i, x in enumerate(incl):
        work[m - a + i] += x
    t = tuple(work)
    assert t == t[::-1]
    assert all(t[j] >= t[j - 1] for j in range(1, (len(t) + 1) // 2))
    return t


@lru_cache(None)
def recursive_filter(Q, ds):
    if Q == 1:
        return (1,)
    L = ds[-1]
    b = (Q + L - 1) // L
    B = b * L
    m = B
    t = recursive_filter(b, ds)
    for r in ds:
        t = multiply(t, gaussian(m, B // r))
        m -= B // r
    assert m == 0
    return t


def gaussian_checks():
    rows = []
    for ds, exact in (((2, 2), F(2, 3)), ((2, 3, 6), F(22, 35)),
                      ((2, 3, 7, 42), F(1090, 1763)),
                      ((2, 3, 7, 43, 1806), F(155038, 250895))):
        L = ds[-1]
        assert lcm(*ds) == L and sum(F(1, r) for r in ds) == 1
        A = 1 - sum(F(1, r * r) for r in ds)
        assert A / (1 - F(1, L * L)) == exact
        for n in range(3 * L):
            val = n - sum(n // r for r in ds)
            assert val >= 0 and (val == 0) == (n % L == 0)
        tested = 0
        if L <= 42:
            for Q in range(2, 43):
                b = (Q + L - 1) // L
                t = recursive_filter(Q, ds)
                small = recursive_filter(b, ds)
                assert 2 * (len(t) - len(small)) == A * (b * L) ** 2
                check_filter(t, Q, expanded=Q <= 8 and L <= 6)
                tested += 1
        rows.append(dict(denominators=ds, coefficient=str(exact),
                         floor_tests=3 * L, expanded_filters=tested))
    return rows


def progression_checks():
    rows = []
    for Q in range(2, 7):
        M = lcm(*range(1, Q + 1))
        t = (1,)
        for s in range(Q // 2 + 1, Q + 1):
            t = multiply(t, (1,) * s)
        p = multiply(multiply(t, t), (1, -2, 1))
        k = len(p)
        count = zeros = positive = repeated = unrectified = 0
        # Grid site a/n. Use gap radius 1/(M*n), so scaled cutoffs are exact.
        for n in (60, 107, 143, 210):
            good = [a * (Q + 1) < n * Q and M * a % n != 0 for a in range(n)]
            f = [sum(max(M * a - n * j, 0) for j in range(1, M)) for a in range(n)]
            for h in range(n):
                strides = []
                for s in range(1, Q + 1):
                    v = s * h % n
                    v = v if 2 * v <= n else v - n
                    if abs(v) * (Q + 1) <= n:
                        strides.append((s, v))
                assert strides
                for a in range(n):
                    sites = [(a + h * j) % n for j in range(k)]
                    if not all(good[x] for x in sites):
                        continue
                    count += 1
                    repeated += int(h != 0 and len(set(sites)) < k)
                    z = [f[x] for x in sites]
                    value = sum(c * w for c, w in zip(p, z))
                    assert value >= 0
                    folded = [M * x % n for x in sites]
                    affine = len({b - a0 for a0, b in zip(folded, folded[1:])}) == 1
                    for s, v in strides:
                        assert all(y - x == v for x, y in zip(sites, sites[s:]))
                        assert all(z[i] + z[i + 2 * s] - 2 * z[i + s] >= 0
                                   for i in range(k - 2 * s))
                        if value == 0:
                            assert all(s * (y - x) == M * v
                                       for x, y in zip(folded, folded[1:]))
                    if value == 0:
                        assert affine
                        zeros += 1
                    else:
                        positive += 1
                        unrectified += int(not affine)
        assert zeros > 0 and unrectified > 0 and repeated > 0
        rows.append(dict(Q=Q, length=k, tuples=count, zero=zeros, positive=positive,
                         repeated_nonconstant=repeated, nonaffine_before_slab=unrectified))
    return rows


if __name__ == "__main__":
    print(json.dumps(dict(cyclotomic=small_filters(), gaussian=gaussian_checks(),
                          grids=progression_checks()), indent=2, sort_keys=True))
