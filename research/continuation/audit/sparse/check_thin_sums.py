"""Exact tests of unequal copies and cost distributions, with integer masses."""
from collections import Counter
from itertools import combinations, product
from json import dumps
from math import gcd


def subsets(U):
    U = sorted(U)
    for j in range(len(U)+1):
        yield from map(set, combinations(U, j))


def sums(U, V):
    return {a+b for a, b in product(U, V)}


def free(U):
    return not any(a < b and 2*b-a in U for a, b in product(U, repeat=2))


counts = Counter()
for A in subsets(range(9)):
    if not free(A):
        continue
    D = sums(A, A)
    for B in subsets(A):
        AB, BB = sums(A, B), sums(B, B)
        for d in (1, 3, 5, 7):
            first = {x for x in A if 2*x-d not in AB and 2*x-2*d not in BB}
            second = {x+d for x in B if 2*x+d not in AB and 2*x+2*d not in D}
            assert not first & second
            assert free(first | second)
            assert len(first | second) >= len(A) + sum(2*x+2*d not in D for x in B) - (
                sum(2*x-d in AB or 2*x-2*d in BB for x in A) +
                sum(2*x+d in AB for x in B))
            counts['partial_copies'] += 1

for T in subsets(range(6)):
    if not 1 <= len(T) <= 4:
        continue
    A = sorted(T)
    D = sorted(sums(A, A))
    for masses in product([1, 2], repeat=len(A)):
        p = dict(zip(A, masses))
        den = sum(masses)
        tests = [(len(sums(B, B)), sum(p[x] for x in B)) for B in subsets(T)]
        # q_j units, normalizer qden. Test exact capped and concave profiles.
        for weighted in (False, True):
            if not weighted:
                M = min(a*den//b for a, b in tests if b)
                q = [1]*M + [0]*(len(D)-M)
            else:
                q = list(range(len(D), 0, -1))
            qden = sum(q)
            if any(sum(q[:a])*den < b*qden for a, b in tests):
                continue
            counts['admissible_profiles'] += 1
            for raw in product([-2, 0, 3], repeat=len(A)):
                c = dict(zip(A, raw))
                f = sorted(min(c[x]+c[y] for x, y in product(A, repeat=2) if x+y == s)
                           for s in D)
                for t in sorted(set(raw)):
                    left = sum(w for z, w in zip(f, q) if z <= 2*t)
                    right = sum(p[x] for x in A if c[x] <= t)
                    assert left*den >= right*qden
                    counts['distribution_inequalities'] += 1
                assert den*sum(a*b for a, b in zip(f, q)) <= 2*qden*sum(
                    c[x]*p[x] for x in A)
                counts['cost_inequalities'] += 1
print(dumps(dict(counts), indent=2, sort_keys=True))
