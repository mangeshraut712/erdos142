#!/usr/bin/env python3
"""Exact finite checks for the greedy equations and fractional entropy identities."""

from collections import Counter
from fractions import Fraction as F
from functools import reduce
from itertools import combinations, combinations_with_replacement, permutations, product
from math import factorial
from operator import or_, mul
import json


def points(bits):
    while bits:
        low = bits & -bits
        yield low
        bits ^= low


def poly_subsets(shape):
    edges = list(shape)
    for n in range(len(edges)+1):
        for part in combinations(edges, n):
            yield n, reduce(or_, part, 0)


def series_test(n, k, edges, theta, q=7, degree=6):
    """Compute state probabilities in Q[t]/(t^(degree+1)) by forward equations."""
    states = range(1 << n)
    sites = [1 << i for i in range(n)]
    z = {x: F(2*(i+1), n+1) for i, x in enumerate(sites)}
    links = {x: [E ^ x for E in edges if E & x] for x in sites}
    a = {x: sum(reduce(mul, (z[y] for y in points(L)), F(1))
                for L in links[x]) / F(q ** (k-1)) for x in sites}
    coeff = {
        x: [(r*(k-1), z[x] * ((1-theta)*a[x])**r / (q*factorial(r)))
            for r in range(1 + degree // (k-1))] for x in sites
    }
    induced = {S: sum(E & S == E for E in edges) for S in states}
    jumps = [(S, x, induced[S | x] - induced[S]) for S in states
             for x in sites if not x & S]
    prob = [[F(0) for _ in states] for _ in range(degree+1)]
    prob[0][0] = F(1)
    totals = Counter()
    for j in range(1, degree+1):
        departures = F(0)
        completions = F(0)
        for S, x, ell in jumps:
            flow = sum(prob[j-1-r][S]*weight for r, weight in coeff[x]
                       if r < j) * theta**ell / j
            prob[j][S] -= flow
            prob[j][S | x] += flow
            departures += flow
            completions += ell * flow
        assert sum(prob[j]) == 0
        assert departures == sum(prob[j][S]*S.bit_count() for S in states)
        assert completions == sum(prob[j][S]*induced[S] for S in states)
        totals["state_and_integrated_flow_checks"] += 3

    tails = [row[:] for row in prob]
    for row in tails:
        for x in sites:
            for S in states:
                if not S & x:
                    row[S] += row[S | x]
    for U in states:
        u = U.bit_count()
        if u <= degree:
            assert all(tails[j][U] == 0 for j in range(u))
            leading = theta**induced[U] * reduce(mul, (z[x]/q for x in points(U)), F(1))
            assert tails[u][U] == leading
            totals["leading_coefficient_checks"] += 1
        for j in range(1, degree+1):
            rhs = F(0)
            for x in points(U):
                V = U ^ x
                for count, children in poly_subsets(links[x]):
                    event = V | children
                    factor = (theta-1)**count
                    if not factor:
                        continue
                    for r, weight in coeff[x]:
                        if r < j:
                            row = tails[j-1-r]
                            rhs += factor * weight * (row[event] - row[event | x])
            assert tails[j][U] * j == rhs
            totals["marked_derivative_checks"] += 1
    totals["processes"] += 1
    return totals


def greedy_checks():
    result = Counter()
    for k in (2, 3):
        candidates = [E for E in range(16) if E.bit_count() == k]
        for mask in range(1 << len(candidates)):
            edges = [E for i, E in enumerate(candidates) if mask >> i & 1]
            for theta in (F(0), F(1, 2), F(1)):
                result.update(series_test(4, k, edges, theta))
    for k in (2, 3, 4, 5):
        edges = [sum(1 << (i+j*step) for j in range(k))
                 for i in range(6) for step in range(1, 6)
                 if i+(k-1)*step < 6]
        for theta in (F(0), F(1, 3), F(1)):
            result.update(series_test(6, k, edges, theta))
    return dict(result)


def fractional_checks():
    """The truncated positive series for -log(u) gives a rational certificate."""
    grid = [F(i, 12) for i in range(13)]
    cost = {}
    for u in grid:
        t = (1-u)/(1+u)
        cost[u] = u * (2*t + F(2, 3)*t**3)
    counts = {}
    for k in range(3, 8):
        cnt = 0
        for weights in combinations_with_replacement(grid, k):
            if sum(weights) > k-1:
                continue
            prod = reduce(mul, weights, F(1))
            assert sum(cost[u] for u in weights) >= F(17, 8)*prod
            cnt += 1
        counts[k] = cnt
    return counts


def orientation_checks():
    """Exhaust all edge assignments and all total orders on five sites."""
    n = 5
    edges = list(combinations(range(n), 3))
    total_assignments = 0
    permutations_tested = 0
    total_hypergraphs = 1 << len(edges)
    for mask in range(total_hypergraphs):
        H = [e for i, e in enumerate(edges) if mask >> i & 1]
        # e^(-1/g^h)=1/2, and 6 is the largest possible site degree.
        def score(choice):
            loads = [0]*n
            for x in choice:
                loads[x] += 1
            return sum(1 << (6-a) for a in loads)
        optimum = max(map(score, product(*H)))
        total_assignments += 3**len(H)
        ordered = 0
        for order in permutations(range(n)):
            choice = [max(e, key=order.__getitem__) for e in H]
            ordered = max(ordered, score(choice))
            permutations_tested += 1
        assert ordered == optimum
    return dict(graphs=total_hypergraphs, assignments=total_assignments,
                order_tests=permutations_tested)


if __name__ == "__main__":
    print(json.dumps({"greedy": greedy_checks(), "fractional": fractional_checks(),
                      "orientations": orientation_checks()}, indent=2, sort_keys=True))
