#!/usr/bin/env python3
"""Offline finite checks for (U105)--(U109). The limiting claims use the proof."""
import itertools
import json
import math
from collections import Counter, defaultdict
from fractions import Fraction as F


def total_variation(left, right):
    return sum(abs(left.get(i, 0) - right.get(i, 0)) for i in left.keys() | right.keys()) / 2


def parity_count(bottom, length, modulus):
    """Number of odd representatives in a consecutive block, with at most one wrap."""
    start = bottom % modulus
    stop = min(modulus, start + length)
    return stop // 2 - start // 2 + (length - (stop - start)) // 2


def check_residues():
    cases = 0
    for modulus in (7, 9, 11, 13, 23, 25, 41, 53):
        for length in range(1, modulus):
            for base in range(modulus):
                for sign in (-1, 1):
                    bottom = base + (1 if sign == 1 else -length)
                    actual = sum((base + sign * i) % modulus % 2 for i in range(1, length + 1))
                    assert actual == parity_count(bottom, length, modulus)
                    assert abs(2 * actual - length) <= 2
                    cases += 1
    for n in (100, 1024, 4096 * 48):
        modulus = 3 ** (1 + math.ceil(10 * math.log(n, 3)))
        length = n ** 8
        assert modulus > n ** 10
        for base in (0, 1, length - 1, length, length + 1, modulus - length - 1,
                     modulus - length, modulus - length + 1, modulus - 2, modulus - 1):
            for sign in (-1, 1):
                odd = parity_count(base + (1 if sign == 1 else -length), length, modulus)
                assert abs(2 * odd - length) <= 2
                cases += 1
    return cases


def check_small_group():
    """Exact CRT posterior and two signed updates on a small cyclic group."""
    N = (7, 9, 11)
    M = math.prod(N)
    axes = [M // n * pow(M // n, -1, n) % M for n in N]
    shifts = [c * axis % M for axis in axes for c in range(1, 7)]
    assert len(set(shifts)) == len(shifts)
    diff = Counter((i - j) % M for i, j in itertools.product(shifts, repeat=2))
    for observation in range(M):
        posterior = [(observation - i) % M for i in shifts]
        assert Counter((i - j) % M for i, j in itertools.product(posterior, repeat=2)) == diff

    k = [sum((x % n) % 2 for n in N) for x in range(M)]
    f = [1 + 2 * (v == 1) + 7 * (v == 0) for v in k]
    r = [sum(f[(x - t) % M] for t in shifts) for x in range(M)]
    propagated = [sum(r[(x - t) % M] * cnt for t, cnt in diff.items()) for x in range(M)]
    first = [sum(r[(x + t) % M] for t in shifts) for x in range(M)]
    assert propagated == [sum(first[(x - t) % M] for t in shifts) for x in range(M)]
    assert sum(propagated) == len(shifts) ** 2 * sum(r)

    # Verify the Cauchy bound on the restricted integral for several signed factors.
    H = len(shifts) ** 2
    paths = []
    for x in range(M):
        for shift, count in diff.items():
            y = (x + shift) % M
            if 2 * r[y] <= r[x] and propagated[y] <= 2 * H * r[y]:
                paths.append((x, y, count))
    assert paths
    for a, b in ((3, 2), (5, 11), (7, 19), (17, 3)):
        src = [((a * i) % 17) - 8 for i in range(M)]
        dst = [((b * i) % 19) - 9 for i in range(M)]
        lhs = sum(abs(src[x] * dst[y]) * cnt for x, y, cnt in paths)
        assert lhs ** 2 <= H ** 2 * sum(i ** 2 for i in src) * sum(i ** 2 for i in dst)
    return dict(group_order=M, distinct_shifts=len(shifts), posterior_laws=M, good_pairs=len(paths))


def step(dist, n):
    result = defaultdict(F)
    for k, x in dist.items():
        result[k - 1] += x * k / (2 * n)
        result[k] += x / 2
        result[k + 1] += x * (n - k) / (2 * n)
    assert sum(result.values()) == 1
    return dict(result)


def check_weights(A, C, s, m):
    n = A * s
    assert math.log((A - 2) / 8) >= 4 * (C + 1)
    assert 2 * m + 1 <= s
    p = {k: ((k - s + 1) * (2 * s - k)) ** 2 for k in range(s, 2 * s)}
    Z = sum(p.values())
    p = {k: F(a, Z) for k, a in p.items()}
    q1 = step(p, n)
    q2 = step(q1, n)
    for k in range(s, 2 * s):
        # Check the reversed-density computation directly, without storing 2^n.
        def density(j):
            return p.get(j, F()) / math.comb(n, j)
        def updates(j):
            return ((n-j) * density(j+1) + j * density(j-1) + n * density(j)) / (2 * n)
        assert updates(k) == q1[k] / math.comb(n, k)
        assert ((n-k) * updates(k+1) + k * updates(k-1) + n * updates(k)) / (2*n) == q2[k] / math.comb(n, k)
        assert n * math.log(2) + math.log(float(p[k])) - math.log(math.comb(n, k)) > n / 2
        if k + 1 in p:
            assert density(k + 1) * (A - 2) <= 8 * density(k)
    chi = sum((p.get(k, 0) - q2[k]) ** 2 / q2[k] for k in q2)
    kl = sum(float(v) * math.log(float(v / q2[k])) for k, v in p.items())
    assert 0 < kl <= float(chi) < 1000 / s ** 2
    final = q1
    for _ in range(2 * m):
        final = step(final, n)
    tv = total_variation(q1, final)
    assert F(m, 2 * n) <= tv <= (m * total_variation(p, q2))
    # Condition on every possible initial level. Count the lower tail using
    # integer path multiplicities instead of a floating-point matrix power.
    failure = F()
    for start in p:
        paths = {start: 1}
        for _ in range(2 * m):
            nxt = Counter()
            for k, multiplicity in paths.items():
                nxt[k-1] += multiplicity * k
                nxt[k] += multiplicity * n
                nxt[k+1] += multiplicity * (n - k)
            paths = nxt
        denom = (2 * n) ** (2 * m)
        assert sum(paths.values()) == denom
        bad = sum(cnt for k, cnt in paths.items() if 3 * (k - start) < 2 * m)
        failure += p[start] * F(bad, denom)
        for k in paths.keys() & p.keys():
            if 3 * (k - start) >= 2 * m:
                assert p[k] * math.comb(n, start) * (A - 2) ** (k-start) <= p[start] * math.comb(n, k) * 8 ** (k-start)
    assert float(failure) < math.exp(-m/100)
    return dict(A=A, C=C, n=n, s=s, m=m, tv=float(tv), kl_times_s_squared=kl*s*s, chi_times_s_squared=float(chi)*s*s, lower_tail=float(failure))


def main():
    checks = dict(
        parity_cases=check_residues(),
        exact_small_group=check_small_group(),
        fair_weight_examples=[check_weights(A, C, s, m) for A, C, s, m in
                              [(4096, 0.5, 16, 3), (4096, 0.5, 32, 6),
                               (4096, 0.5, 64, 8), (32768, 1, 48, 9)]],
        status="passed",
        scope="Finite identities and examples only. The asymptotic proof uses the manuscript."
    )
    print(json.dumps(checks, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
