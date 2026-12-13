"""Finite checks for the accompanying proof. Uses only the Python standard library."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
import json
import sys

if not __debug__:
    sys.exit("Run without -O so the checks execute.")


def free(points, k):
    """Check by direct enumeration of progressions in a one-based set."""
    return not any(all(x + d*i in points for i in range(1, k))
                   for x in points
                   for d in range(1, (max(points)-x)//(k-1)+1))


def solve(k, n_max):
    """Exact maxima by inclusion/exclusion, retaining every optimum up to 9."""
    r = [0]
    words = {0: [0]}
    forbids = [[sum(1 << (i-d*h) for h in range(1, k))
                for d in range(1, i//(k-1)+1)] for i in range(n_max)]
    for n in range(1, n_max+1):
        best = r[-1]
        winners = []
        def search(i, mask, count):
            nonlocal best, winners
            # After the first bit the exact unrestricted suffix bound is available.
            if i and count + r[n-i] < best + (n > 9):
                return
            if i == n:
                if count > best:
                    best, winners = count, []
                if n <= 9:
                    winners.append(mask)
                return
            if all(mask & edge != edge for edge in forbids[i]):
                search(i+1, mask | (1 << i), count+1)
            search(i+1, mask, count)
        search(0, 0, 0)
        r.append(best)
        if n <= 9:
            words[n] = winners
            brute = [b for b in range(1 << n)
                     if free({i+1 for i in range(n) if b >> i & 1}, k)]
            assert best == max(b.bit_count() for b in brute)
            assert sorted(winners) == [b for b in brute if b.bit_count() == best]
    return r, words


def check_ternary(k, counts):
    r, words = solve(k, 27)
    powers = (1, 3, 9, 27)
    P = {m: 1 + sum(r[i] for i in powers if i < m) for m in powers}
    D = {m: 2*P[m] - 1 - r[m] for m in powers}
    for m in powers:
        assert 0 <= D[m] < r[m]
        for x in range(m+1):
            if x < m:
                assert r[x] + r[m-1-x] <= 2*P[m]-2
            assert m*r[x] <= x*r[m] + m*D[m]
            counts["digit_splits"] += 1
        if m == 27:
            break
        assert D[3*m] == D[m] + 3*r[m] - r[3*m]
        assert 2*r[m] <= r[3*m] <= 3*r[m]
        e = F(D[m], r[m])
        ep = F(D[3*m], r[3*m])
        ratio = F(3*r[m], r[3*m])
        assert ep == e*F(r[m], r[3*m]) + ratio - 1
        errors = []
        for N in range(m, 3*m+1):
            difference = F(N*(2*P[m]-1), m) - r[N]
            assert (F(N, m)-1)*D[m] <= difference <= 4*D[3*m]
            errors.append(difference/r[N])
            counts["upper_estimates"] += 1
        assert ep <= max(errors) <= 12*ep
        assert sum(err/N for N, err in zip(range(m, 3*m), errors)) >= e/9
        for b in words[m]:
            for x in range(m+1):
                t = (b & ((1 << x)-1)).bit_count()
                if x:
                    assert r[x-1] <= t+D[m]-1
                assert abs(m*t-x*r[m]) <= m*D[m]
                counts["block_prefixes"] += 1
    for blocks in product(*(words[m] for m in powers[:-1])):
        sites, support = {1}, {1}
        for m, block in zip(powers, blocks):
            sites.update(2*m+i for i in range(m) if block >> i & 1)
            support.update(range(2*m, 3*m))
        assert free(sites, k)
        counts["ternary_assemblies"] += 1
        for N in range(1, 27):
            a = sum(x <= N for x in sites)
            w = sum(x <= N for x in support)
            m = max(x for x in powers if x <= N)
            b = a - P[m]
            assert 4*a >= r[N]+3+D[m]+3*b
            assert abs(F(N*a, w*r[N])-1) <= 21*F(D[3*m], r[3*m])+F(2, r[m])
            counts["assembled_prefixes"] += 1
    return r


def check_c3(counts):
    # All thresholds below follow from feasible witnesses alone.
    witness = {
        14: {1,2,4,5,10,11,13,14},
        20: {1,2,6,7,9,14,15,18,20},
        26: {1,2,5,7,11,16,18,19,23,24,26},
        32: {1,2,4,8,9,11,19,22,23,26,28,31,32},
        58: {1,2,5,6,12,14,15,17,21,31,38,39,42,43,49,51,52,54,58},
    }
    states = [frozenset()]
    levels = []
    for i in range(1, 59):
        # Appending i could only create a progression ending at i.
        states += [p | {i} for p in states if all(2*x-i not in p for x in p)]
        if i in witness:
            b = witness[i]
            assert min(b) >= 1 and max(b) <= i and free(b, 3)
            states = [p for p in states if 19*len(p) > 15*len(b)]
            levels.append(len(states))
    assert levels == [23, 19, 2, 3, 0]
    r, _ = solve(3, 58)
    assert all(r[n] == len(v) for n, v in witness.items())
    a = {1,2,4,5,10,12,13,17,26,27,31,34,38,43,46}
    assert free(a, 3)
    fractions = [F(sum(x <= n for x in a), r[n]) for n in range(1, 59)]
    assert min(fractions) == F(15, 19)
    assert min(fractions[:-1]) == F(4, 5)
    counts["finite_optimum_prefixes"] = len(fractions)
    return {"levels":levels, "minimum":str(min(fractions)), "r3_by_length":r}


def check_rotation(k, counts):
    r, words = solve(k, 9)
    for m in range(1, 10):
        d = (m-1)//(k-1)
        def score(b):
            return min(F((b & ((1 << x)-1)).bit_count(), x) for x in range(1, m+1))
        masks = [b for b in range(1 << m)
                 if free({i+1 for i in range(m) if b >> i & 1}, k)]
        opt = max(map(score, masks))
        for n in range(1, 10):
            for w in words[n]:
                period = n+d
                sums = [0]
                for i in range(period):
                    sums.append(sums[-1]+period*((w >> i)&1)-r[n])
                assert sums[-1] == 0
                start = sums.index(min(sums))
                rotated = sum(((w >> ((start+i) % period)) & 1) << i for i in range(m))
                assert rotated in masks
                assert opt >= score(rotated) >= F(r[n], period)
                counts["periodic_rotations"] += 1


def check_large_k(counts):
    for k in range(4, 101):
        total = 0
        for L in (1,2,4,8,16,32,64,128,256,512):
            g = 2*L//(k-1)
            assert (k-1)*(1+g) > 2*L and 0 <= g < L
            total += g
            assert total*(k-1) <= 4*L-2
            for N in range(L, 2*L):
                available = N-total+max(0,L+g-1-N)
                assert available*(k-1) >= N*(k-5)
                counts["dyadic_lengths"] += 1
    for k in range(9, 1002, 6):
        for n, holes in [(2*k-1, {k}), (3*k, {k-2,2*k-4,3*k-6})]:
            # Exhaust all positive steps and starts, without materializing long APs.
            for d in range(1, (n-1)//(k-1)+1):
                for a in range(1, n-d*(k-1)+1):
                    assert any(0 <= h-a <= d*(k-1) and (h-a)%d == 0 for h in holes)
                    counts["progressions_hit"] += 1
        assert k%3 == (2*k)%3 == 0
        counts["obstruction_parameters"] += 1


def check_smoothing(counts):
    # Optimize over sets supported in [0,h). This family is closed under
    # taking shifted suffixes. In (17) the translated test word fits if n<=h.
    for h in (5, 9, 12):
        for k in (3, 4, 5):
            r, _ = solve(k, h)
            masks = [tuple(i for i in range(h) if b >> i & 1) for b in range(1 << h)]
            masks = [m for m in masks if free(set(m), k)]
            # Every weight is positive, so a strict subset cannot be optimal.
            maskset = {frozenset(m) for m in masks}
            masks = [m for m in masks if all(frozenset(m) | {i} not in maskset
                                               for i in range(h) if i not in m)]
            cache = {}
            def weights(t):
                return [t/((t+j)*(t+j+1)) for j in range(h)]
            def maxima(t):
                if t not in cache:
                    w = weights(t)
                    scores = [(sum(w[i] for i in m), m) for m in masks]
                    best = max(x for x, _ in scores)
                    cache[t] = best, [m for x, m in scores if x == best]
                return cache[t]
            def val(t):
                return maxima(t)[0]
            for n in range(1, h+1):
                for root in (1, 2, 3, 5):
                    b = F(root**2)
                    assert val(n*b)/(1+1/b) <= F(r[n], n) <= (1+F(1,root))**2*val(n/b)
                    counts["smooth_comparisons"] += 1
            for t in [F(1,5),F(1,2),F(2,3),F(1),F(3,2),F(2),F(7,2),F(5),F(12),F(36)]:
                w = weights(t)
                V, winners = maxima(t)
                assert val(2*t) <= V <= val(t/2)
                p = []
                for j, weight in enumerate(weights(2*t)):
                    p.append((weight-sum(p[i]*w[j-i] for i in range(j)))/w[0])
                    assert p[-1] >= 0 and sum(p) <= 1
                for m in winners:
                    # Beyond h the deficit is exactly t/(t+j), hence decreasing.
                    gaps = [t/(t+j)-sum(w[i] for i in m if i>=j)/V for j in range(h+1)]
                    assert gaps[0] == min(gaps) == 0
                    D = max(gaps)
                    assert D*D/8 <= val(t/2)/V-1 and 1-val(2*t)/V <= 2*D
                    counts["maximizer_discrepancies"] += 1


def main():
    counts = Counter()
    for k in range(3, 28):
        check_ternary(k, counts)
    for k in range(3, 11):
        check_rotation(k, counts)
    check_large_k(counts)
    check_smoothing(counts)
    data = check_c3(counts)
    print(json.dumps({"status":"PASS", "checks":dict(counts), "three_term":data},
                     sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
