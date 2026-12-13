"""Exact finite checks for thinning a product of two shift sets.

Run with standard Python without -O. Sites are labeled pairs, so equal sums
use separate coins. All comparisons use rational numbers. These tests
check finite identities, not the asymptotic density-increment argument.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
import json
from math import prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def mean(seq):
    seq = tuple(seq)
    return Q(sum(seq), len(seq))


def dot(a, b):
    return mean(x*y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))


def sq(a):
    return dot(a, a)


def shift(a, t):
    return tuple(a[(x-t) % len(a)] for x in range(len(a)))


def average_rows(rows):
    return tuple(map(mean, zip(*rows)))


def weighted(rows, weights):
    return tuple(sum(weights[t]*rows[t][x] for t in weights)
                 for x in range(len(next(iter(rows.values())))))


def fiber_geometry(F, Z, unit, sites, Y, T, stats):
    """Disintegrate a nonempty set of retained labeled pairs."""
    m = len(F)
    fibers = {t: tuple(y for y, u in sites if u == t) for t in T}
    weights = {t: Q(len(B), len(sites)) for t, B in fibers.items() if B}
    assert sum(weights.values()) == 1
    stats["unequal_positive_weights"] += int(len(set(weights.values())) > 1)
    X = {y: shift(F, y) for y in Y}
    P = average_rows([X[y] for y in Y])
    Pt = {t: average_rows([X[y] for y in fibers[t]]) for t in weights}
    actual = {t: shift(Pt[t], t) for t in weights}
    ideal = {t: shift(P, t) for t in weights}
    R = weighted(actual, weights)
    R0 = weighted(ideal, weights)
    assert R == average_rows([shift(F, y+t) for y, t in sites])
    assert R0 == sum_shifts(P, weights)
    energy = mean(Z[(y+t-z-u) % m] for (y, t), (z, u) in product(sites, repeat=2))
    assert sq(R) == unit*energy
    # Squared norm of a convolution against a difference of shifts.
    cross = {(t, u): dot(P, shift(P, u-t)) for t, u in product(weights, repeat=2)}
    assert sq(R0) == sum(weights[t]*weights[u]*v for (t, u), v in cross.items())
    for (t, u), v in cross.items():
        assert dot(ideal[t], ideal[u]) == v
        assert v == unit*mean(Z[(y+t-z-u) % m] for y, z in product(Y, repeat=2))
        stats["correlations_under_differences"] += 1
    # Compare the two conditional means using the same weights throughout.
    within = sum(weights[t]*sq(sub(Pt[t], P)) for t in weights)
    second = sum(weights[t]*sq(Pt[t]) for t in weights)
    spread = sum(weights[t]*sq(sub(actual[t], R)) for t in weights)
    target = sum(weights[t]*sq(sub(ideal[t], R0)) for t in weights)
    assert spread == second-sq(R) >= 0
    assert target == sq(P)-sq(R0) >= 0
    assert target == sum(weights[t]*weights[u]*sq(sub(ideal[t], ideal[u]))
                         for t, u in product(weights, repeat=2))/2
    around_R = sum(weights[t]*sq(sub(ideal[t], R)) for t in weights)
    assert around_R == target+sq(sub(R0, R))
    assert target <= around_R <= 2*within+2*(second-sq(R))
    assert sq(sub(R, R0)) <= within
    stats["fiber_variances"] += 1
    stats["positive_variances"] += int(target > 0 and spread > 0 and within > 0)
    return energy


def sum_shifts(a, weights):
    return tuple(sum(w*a[(x-t) % len(a)] for t, w in weights.items())
                 for x in range(len(a)))


def model(m, occupied, host, shifts, Y, T, stats):
    G = range(m)
    assert occupied <= host and {(-t) % m for t in shifts} == set(shifts)
    F = tuple(Q(x in occupied) for x in G)
    beta, d = Q(len(host), m), Q(len(occupied), len(host))
    for _ in range(2):
        F = average_rows([shift(F, t) for t in shifts])
    assert mean(F) == d*beta and any(0 < t < 1 for t in F)
    unit = d*d*beta
    Z = tuple(dot(F, shift(F, h))/unit for h in G)
    A = tuple(product(Y, T))
    n = len(A)
    sums = tuple((y+t) % m for y, t in A)
    assert len(set(sums)) < n
    domain = {(x+a) % m for a in sums for x in G if F[x]}
    beta1 = Q(len(domain), m)
    R = max(max(F)/d, Q(11, 10))  # exp(u)
    assert max(Z) == Z[0] <= R
    c = beta/(beta1*R**2)
    full = (1 << n)-1
    sets = {mask: tuple(site for i, site in enumerate(A) if (mask >> i) & 1)
            for mask in range(full+1)}
    masks = {t: sum(1 << i for i, (_, u) in enumerate(A) if u == t) for t in T}
    one = Counter()
    # For each possible row sum enumerate independent successes and failures.
    for s in domain:
        probabilities = [F[(s-a) % m]/(d*R) for a in sums]
        assert all(0 <= v <= 1 for v in probabilities)
        for mask in sets:
            one[mask] += prod(p if (mask >> i) & 1 else 1-p
                              for i, p in enumerate(probabilities))/len(domain)
    assert sum(one.values()) == 1
    energies = {mask: fiber_geometry(F, Z, unit, B, Y, T, stats)
                for mask, B in sets.items() if B}
    energies[0] = Q(0)
    dist = {full: Q(1)}
    for q in range(1, 4):
        # Repeated thinning is intersection of independently retained sets.
        nxt = Counter()
        for a, b in product(dist, one):
            nxt[a & b] += dist[a]*one[b]
        dist = nxt
        assert sum(dist.values()) == 1
        diag = (beta/(beta1*R))**q
        bonus = (diag-(c*Z[0])**q)/n
        assert bonus > 0
        for i, j in product(range(n), repeat=2):
            flags = (1 << i) | (1 << j)
            observed = sum(w for mask, w in dist.items() if (mask & flags) == flags)
            predicted = (c*Z[(sums[i]-sums[j]) % m])**q
            if i == j:
                assert observed == diag > predicted
                stats["true_diagonals"] += 1
            elif sums[i] == sums[j]:
                assert observed == predicted < diag
                stats["distinct_pairs_same_sum"] += 1
            else:
                assert observed == predicted
                stats["distinct_sums"] += 1
        values = tuple(Z[(x-y) % m] for x, y in product(sums, repeat=2))
        Mq = mean(v**q for v in values)
        Mnext = mean(v**(q+1) for v in values)
        total = sum(w*Q(len(sets[a]), n)**2 for a, w in dist.items())
        num = sum(w*Q(len(sets[a]), n)**2*energies[a] for a, w in dist.items())
        assert total == c**q*Mq+bonus
        assert num == c**q*Mnext+bonus*Z[0]
        assert (num/total)**q >= Mq
        stats["weighted_product_moments"] += 1

        # Use an exponential and a moderate cutoff to exercise nonempty losses.
        for threshold in (R**(-3*q), R**(-6*q), Q(2, 3)):
            trimmed = trimmed_num = Q(0)
            for a, w in dist.items():
                keep = sum(a & flag for flag in masks.values()
                           if len(sets[a & flag]) >= threshold*len(Y))
                assert (keep & a) == keep
                r, r1 = Q(len(sets[a]), n), Q(len(sets[keep]), n)
                assert 0 <= r-r1 <= threshold
                assert 0 <= r*r-r1*r1 <= 2*r*threshold
                assert 0 <= r*r*energies[a]-r1*r1*energies[keep] <= (r*r-r1*r1)*Z[0]
                if keep:
                    assert all(not (keep & f) or len(sets[keep & f]) >= threshold*len(Y)
                               for f in masks.values())
                    stats["partial_trimmings"] += int(bool(w) and keep != a)
                trimmed += w*r1*r1
                trimmed_num += w*r1*r1*energies[keep]
            assert 0 <= total-trimmed <= 2*threshold*(beta/(beta1*R))**q
            assert 0 <= num-trimmed_num <= (total-trimmed)*Z[0]
            stats["averaged_trimmings"] += 1


def main():
    stats = Counter()
    model(11, {0, 2, 3}, set(range(11)), (0, 1, 10), (0, 1, 3), (0, 1), stats)
    model(19, {3, 4, 5}, set(range(1, 10)), (0, 1, 18),
          (0, 1, 2, 3), (0, 2), stats)
    model(13, set(range(11)), set(range(13)), (0, 1, 12),
          (0, 2), (0, 2, 4), stats)
    assert all(stats[k] > 0 for k in ("unequal_positive_weights", "partial_trimmings",
                                     "distinct_pairs_same_sum", "positive_variances"))
    print(json.dumps(stats, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
