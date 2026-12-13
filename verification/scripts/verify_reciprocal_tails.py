"""Finite checks for the simultaneous reciprocal-tail comparison, with exact arithmetic."""
from collections import Counter
from fractions import Fraction as Q
from math import isqrt, lcm
import json


def free(points, k):
    if len(points) < k:
        return True
    last = max(points)
    return all(not all(x + i*d in points for i in range(1, k))
               for x in points for d in range(1, (last-x)//(k-1)+1))


def gap(k, length):
    return min(length, 3*length//(k-1))


def crossing(k, length, omitted):
    """Search even with every earlier point and every kept point present."""
    left, right = length+omitted, 3*length-1
    for d in range(omitted+1, (right-1)//(k-1)+1):
        for earlier in range(1, k):
            first = max(1, left-earlier*d)
            if first+(earlier-1)*d < length and first+(k-1)*d <= right:
                return first, d
    return None


def exact(k, bound, counts):
    """Enumerate all subsets, retaining an extremizer at every length."""
    best = [set() for _ in range(bound+1)]
    den = lcm(*range(1, bound+2))
    for mask in range(1 << bound):
        counts['subsets'] += 1
        pts = {j+1 for j in range(bound) if mask >> j & 1}
        if not free(pts, k):
            continue
        if len(pts) > len(best[mask.bit_length()]):
            best[mask.bit_length()] = pts
        # Abel upper bound with the actual count, including its infinite
        # constant tail beyond the last point. Clear every denominator.
        b = len(pts)
        left = 0
        right = den//(bound+1)*b
        for n in range(bound, 0, -1):
            left += (den//n)*(n in pts)
            right += (den//n-den//(n+1))*b
            assert left <= right
            b -= n in pts
            counts['upper_tails'] += 1
    for n in range(1, bound+1):
        if len(best[n-1]) > len(best[n]):
            best[n] = best[n-1]
    return best


def slide(k, length, n, pts, counts):
    a, b = length+gap(k, length), 3*length-1
    den = lcm(*range(a, b+1))
    mass = sum(den//x for x in range(a, b+1))
    totals = []
    for t in range(a-n, b):
        copy = {x+t for x in pts if a <= x+t <= b}
        totals.append((sum(den//x for x in copy), t))
    counts['shifts'] += len(totals)
    assert len(totals) == n+(b-a+1)-1
    assert sum(v for v, _ in totals) == len(pts)*mass
    score, t = max(totals)
    assert score*(n+2*length) >= len(pts)*mass
    counts['sliding_windows'] += 1
    return {x+t for x in pts if a <= x+t <= b}


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    counts = Counter()
    assert crossing(3, 3, 2) == (2, 3)  # The shorter gap permits 2,5,8.
    for k in range(3, 101):
        for length in list(range(1, 101))+[3**j for j in range(5, 10)]:
            assert crossing(k, length, gap(k, length)) is None
            counts['crossing_tests'] += 1
    for k in range(3, 11):
        best = exact(k, 14, counts)
        p = max(x for x in range(3, k+1) if all(x % y for y in range(2, isqrt(x)+1)))
        for n in range(1, len(best)):
            product = {p*(x-1)+u for x in best[n] for u in range(1, p)}
            assert len(product) == (p-1)*len(best[n]) and free(product, k)
            assert max(product) <= p*n
            if p*n < len(best):
                assert len(best[p*n]) >= len(product)
            block = sum(Q(len(product), a*(a+1)) for a in range(p*n, p*(n+1)))
            assert block == Q(p-1, p)*Q(len(best[n]), n*(n+1))
            counts['prime_products'] += 1
            for length in (1, 3, 9):
                kept = slide(k, length, n, best[n], counts)
                assert free(kept, k)
        # Longer greedy inputs test gluing and averaging, without optimality.
        union = set()
        for length in (1, 3, 9, 27):
            n = p*length
            pts = set()
            for x in range(1, n+1):
                if not any(all(x-i*d in pts for i in range(1, k))
                           for d in range(1, (x-1)//(k-1)+1)):
                    pts.add(x)
            assert free(pts, k)
            union |= slide(k, length, n, pts, counts)
            assert free(union, k)
            counts['glued_prefixes'] += 1
        assert sum(Q(x*x+2, x) for x in union) == sum(
            (3 if m == 1 else 2*m-1)*sum(Q(1, x) for x in union if x >= m)
            for m in range(1, max(union)+1))
        counts['weighted_sums'] += 1
    print(json.dumps({'status': 'passed', 'counts': dict(counts)}, sort_keys=True))


if __name__ == '__main__':
    main()
