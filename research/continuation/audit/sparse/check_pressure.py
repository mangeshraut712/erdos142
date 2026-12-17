#!/usr/bin/env python3
"""Exact checks for the two written short-tuple pressure arguments."""
import json
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb, factorial
from operator import or_
from functools import reduce


def vertices(mask):
    while mask:
        vertex = mask & -mask
        yield vertex
        mask ^= vertex


def hypergraph_checks(n=5, q=5):
    """All labelled triple systems, Bernoulli p=1/q, high degree above 3."""
    full = list(range(1 << n))
    triples = [mask for mask in full if mask.bit_count() == 3]
    frontiers = [mask for mask in full if 1 <= mask.bit_count() <= 2]
    weights = [(q - 1) ** (n - mask.bit_count()) for mask in full]
    powers = [q**r for r in range(n + 1)]
    totals = Counter()
    for keep in range(1 << len(triples)):
        H = [f for index, f in enumerate(triples) if keep >> index & 1]
        independent = [all(f & mask != f for f in H) for mask in full]
        W = [weights[i] * independent[i] for i in full]
        Z = sum(W)
        tails = W[:]
        for v in vertices((1 << n) - 1):
            for u in full:
                if not u & v:
                    tails[u] += tails[u | v]
        for t in full:
            assert powers[t.bit_count()] * tails[t] <= Z
            star = sum(W[i] for i in full if not i & t and independent[i | t])
            assert star == tails[t] * (q - 1) ** t.bit_count()
            totals["conditional_identities"] += 1

        degrees = Counter(v for f in H for v in vertices(f))
        high = {v for v in degrees if degrees[v] > 3}
        E0 = [f for f in H if not high.intersection(vertices(f))]
        orientations = Counter(min(high.intersection(vertices(f)))
                               for f in H if f not in E0)
        Z0 = sum(weights[i] for i in full if all(f & i != f for f in E0))
        lower = Fraction(1)
        for a in orientations.values():
            lower *= 1 - (1 - Fraction(q*q - 1, q*q)**a) / q
        assert Fraction(Z, Z0) >= lower
        totals["nonempty_high_edge_models"] += int(bool(orientations))
        totals["labelled_graphs"] += 1

        for t in frontiers:
            groups = [f & ~t for f in H if (t & f).bit_count() == 1]
            avoid = sum(W[i] for i in full if all(g & i != g for g in groups))
            exact = sum(W[i] for i in full if independent[t | i])
            extra = [f & ~t for f in H if (t & f).bit_count() >= 2]
            assert 0 <= avoid - exact <= sum(tails[g] for g in extra)
            partial = 0
            for a in range(len(groups)+1):
                term = 0
                for chosen in combinations(groups, a):
                    union = reduce(or_, chosen, 0)
                    assert tails[union] * powers[union.bit_count()] <= Z
                    if union.bit_count() != 2*a:
                        totals["overlap_terms"] += 1
                    if len(set(chosen)) != a:
                        totals["repeated_link_terms"] += 1
                    term += tails[union]
                assert abs(partial - avoid) <= term
                partial += (-1)**a * term
                assert (-1)**a * (partial - avoid) >= 0
                totals["bonferroni_stages"] += 1
            assert partial == avoid
            totals["frontiers"] += 1
    return dict(sorted(totals.items()))


def binary_counts(limit=10):
    """Orbits of ordered independent tuples under GL on a binary space.

    At each step a vector outside the span becomes the next unit vector.
    A vector inside the span has its already determined coordinates.
    The state merges equal selected sets while preserving multiplicities.
    """
    states = {(0, ()): 1}
    table = [{0: 1}]
    for j in range(1, limit + 1):
        new = defaultdict(int)
        by_rank = Counter()
        for (rank, xs), weight in states.items():
            size = 1 << rank
            by_rank[rank + 1] += weight
            if j < limit:
                new[(rank + 1, xs + (size,))] += weight
            forbidden = {0, *xs}
            forbidden.update(x ^ y for x, y in combinations(xs, 2))
            by_rank[rank] += weight * (size - len(forbidden))
            if j < limit:
                for z in range(1, size):
                    if z not in forbidden:
                        new[(rank, tuple(sorted(xs + (z,))))] += weight
        states = new
        table.append({d: multiplicity for d, multiplicity in by_rank.items()
                      if multiplicity})
    return table


def count_for_dimension(dim, row):
    ways = 0
    for rank, orbits in row.items():
        choices = orbits
        for r in range(rank):
            choices *= (1 << dim) - (1 << r)
        ways += choices
    return ways


def brute_binary(dim):
    """Literal subset test, independent of orbit grouping."""
    counts = Counter()
    for bits in range(1 << ((1 << dim) - 1)):
        xs = {i+1 for i in range((1 << dim)-1) if bits >> i & 1}
        if all(x ^ y not in xs for x, y in combinations(xs, 2)):
            counts[len(xs)] += factorial(len(xs))
    return counts


def log_bounds(v, rounds=25):
    """Outward rational bounds for log(v) via the atanh expansion."""
    assert v > 0
    t = (v - 1) / (v + 1)
    s = 2 * sum(t**(2*r+1) / (2*r+1) for r in range(rounds))
    error = 2 * abs(t)**(2*rounds+1) / ((2*rounds+1) * (1-t*t))
    return s-error, s+error


def binary_checks():
    table = binary_counts(10)
    for dim in [2, 3, 4]:
        brute = brute_binary(dim)
        for j, row in enumerate(table):
            assert count_for_dimension(dim, row) == brute[j]
    samples = []
    for dim in (10, 12, 14):
        m = 2**dim - 1
        assert count_for_dimension(dim, table[3]) == m * (m-1) * (m-3)
        for j in (4, 6, 8, 10):
            degree = (m-1)//2
            assert Fraction(degree*j*j, m*m) < Fraction(1, 10)
            n = count_for_dimension(dim, table[j])
            E = Fraction(degree*j*j, 3*m*m)
            lo, hi = log_bounds(Fraction(n, m**j))
            left = (lo / j + E) * 10**10
            right = (hi / j + E) * 10**10
            lo_int = left.numerator // left.denominator
            hi_int = -((-right.numerator) // right.denominator)
            assert 0 <= hi_int-lo_int <= 2
            samples.append(dict(m=m, j=j, count=n, E=str(E),
                                normalized_error_times_1e10=[lo_int, hi_int]))
    return dict(orbit_counts_by_size_and_rank=table, samples=samples)


if __name__ == "__main__":
    print(json.dumps({"local": hypergraph_checks(), "regular": binary_checks()},
                     sort_keys=True, indent=2))
