"""Certify (N2) and the small four-class cases of (N4) by a finite support search, using only integer arithmetic."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
import json
from math import ceil, prod


# (k, excess degree): (maximum colors, minimum multiplicity, tested supports)
TARGETS = {
    (15, 0): (2, 3, 204),
    (21, 0): (2, 2, 4309), (21, 1): (2, 3, 9992),
    (23, 0): (2, 2, 12037), (23, 1): (2, 3, 20138),
    (25, 0): (3, 3, 21133), (25, 1): (2, 5, 29693),
    (27, 0): (4, 2, 29239), (27, 1): (4, 2, 35794), (27, 2): (2, 6, 40198),
    (29, 0): (3, 3, 34201), (29, 1): (3, 3, 37885),
    (31, 0): (5, 3, 35932),
}


def profiles(total, length, least=1):
    """All nondecreasing length-part compositions with no zero parts."""
    if length == 0:
        if total == 0:
            yield ()
        return
    for first in range(least, total // length + 1):
        for tail in profiles(total - first, length - 1, first):
            yield (first,) + tail


def components(sizes, budget):
    """Partition indexed classes into groups, charging g-1 for each group of g."""
    if budget == 0 or len(sizes) < 2:
        yield tuple((1, value) for value in sizes)
        return
    for charge in range(min(len(sizes), budget + 1)):
        for others in combinations(range(1, len(sizes)), charge):
            rest = tuple(x for j, x in enumerate(sizes) if j and j not in others)
            count = sizes[0] + sum(sizes[j] for j in others)
            for tail in components(rest, budget - charge):
                yield ((charge + 1, count),) + tail


def least_union(groups, h):
    # A 0/1 subset sum with a cost. Store the minimum cost per cardinality.
    costs = {0: 0}
    for width, size in groups:
        for i, cost in list(costs.items()):
            j = i + width
            if j <= h:
                costs[j] = min(costs.get(j, cost + size), cost + size)
    assert h in costs
    return costs[h]


def bounds(k, degree):
    alpha = Fraction(k - degree - 1, k - 1)
    assert alpha > 0
    for s in range(2, k + 1):
        r = ceil(alpha * (s - 1)) - 1
        h = r + 1
        assert r < s - 1
        if r == 0:
            continue
        # The balanced profile maximizes the sum of the h smallest parts.
        if h * (k // s) + max(0, h + k % s - s) < k - degree:
            continue
        for sizes in profiles(k, s):
            if sum(sizes[:h]) < k - degree:
                continue
            for groups in components(sizes, r - 1):
                excess = least_union(groups, h) - (k - degree)
                assert 0 <= excess < sizes[0]
                yield excess, h, sizes[0]


def supports(k, prime, length):
    """Each of the first k-prime residues occurs twice, the rest once."""
    m = k - prime
    assert 0 <= m < prime
    for t in range(m + 1):
        u = length - 2 * t
        if not 0 <= u <= prime - m:
            continue
        for twice in combinations(range(m), t):
            for once in combinations(range(m, prime), u):
                x = twice + once + tuple(i + prime for i in twice)
                if x[0] <= k - 1 - x[-1]:
                    yield x


def coefficients(x, g, h, excess):
    """Enumerate candidate U up to nonzero scalar by the pigeonhole principle."""
    if excess == 0:
        yield 1, 0, 0
    elif excess == 1:
        for i, j in combinations(range(h + 1), 2):
            yield x[j] * g[j] - x[i] * g[i], g[i] - g[j], 0
    else:
        assert excess == 2 and h == 2
        rows = [(y, y * t, y * t * t) for t, y in zip(x[:5], g[:5])]
        for i, j, l in combinations(range(5), 3):
            a, b, c = (v - w for v, w in zip(rows[i], rows[j]))
            d, e, f = (v - w for v, w in zip(rows[i], rows[l]))
            yield b*f - c*e, c*d - a*f, a*e - b*d


def exclude(k, degree, prime, excess, h, mult):
    count = 0
    for x in supports(k, prime, k - degree + excess):
        count += 1
        zeros = set(range(k)).difference(x)
        g = [prod(i - j for j in zeros) for i in x]
        for a, b, c in coefficients(x, g, h, excess):
            assert a or b or c
            vals = set()
            for t, y in zip(x, g):
                z = y * (a + t * (b + t * c))
                if not z:
                    break
                vals.add(z)
                if len(vals) > h:
                    break
            else:
                freq = Counter(y * (a + t * (b + t * c)) for t, y in zip(x, g))
                assert min(freq.values()) < mult, (k, x, freq)
    return count


def main():
    tested = {}
    ratios = {}
    for degree, prime in [(4, 7), (8, 11), (16, 19)]:
        assert prime == degree + 3
        assert all(prime % d for d in range(2, prime))
        for k in range(prime, 2 * degree, 2):
            cases = list(bounds(k, degree))
            ratios[k] = str(Fraction(k - degree - 1, k - 1))
            for e in sorted({case[0] for case in cases}):
                h = max(j for i, j, _ in cases if i == e)
                mult = min(m for i, _, m in cases if i == e)
                assert mult > e
                count = exclude(k, degree, prime, e, h, mult)
                tested[k, e] = h, mult, count
    assert tested == TARGETS, tested
    # Four-class exception for even D=2u. The u=4 row is already covered.
    small = {}
    for u, p in [(3, 11), (4, 11), (5, 13), (6, 17)]:
        assert 2*u+1 < p <= 4*u-1 and all(p % d for d in range(2, p))
        small[u] = exclude(4*u-1, 2*u, p, 0, 2, u-1)
    assert small == {3: 296, 4: 204, 5: 724, 6: 11012}
    print(json.dumps(dict(four_class_supports=small, odd_rank_ratios=ratios, cases=len(tested),
                          supports=sum(v[2] for v in tested.values()), survivors=0)))


if __name__ == '__main__':
    main()
