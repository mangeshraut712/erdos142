"""Exact finite checks of the mixed sumset and periodic bounds D41--D45."""

from collections import Counter
from functools import lru_cache
from itertools import combinations, product
import json


def free(sites, k, width):
    return all(any(x+i*d not in sites for i in range(1, k))
               for x in sites for d in range(1, (width-1-x)//(k-1)+1))


@lru_cache(None)
def hosts(n, k):
    return tuple(s for size in range(1, n+1)
                 for subset in combinations(range(n), size)
                 if free((s := frozenset(subset)), k, n))


@lru_cache(None)
def maximum(n, k):
    # Insert sites in order, checking only progressions ending at that site.
    allowed = {0}
    for x in range(n):
        previous = [sum(1 << (x-i*d) for i in range(1, k))
                    for d in range(1, x//(k-1)+1)]
        allowed |= {mask | (1 << x) for mask in allowed
                    if all(mask & edge != edge for edge in previous)}
    return max(mask.bit_count() for mask in allowed)


def sums(a, b):
    return {x+y for x in a for y in b}


def reflect(a, b, width):
    other = {width-1-y for y in b}
    return other if len(sums(a, other)) < len(sums(a, b)) else b


def periodic(a, b, n, k, t, stats):
    """Search all allowed offsets and inspect arithmetic tuples modulo P."""
    b = reflect(a, b, n)
    s = sums(a, b)
    period = 2*n+t
    length = (k-2)*n + ((k-1)//2)*t
    cutoff = length//(k-1)
    total = len(a)+len(b)
    marked = 0
    best = set()
    for p in range(t+1):
        second = {n+p+y for y in b}
        all_sites = a | second
        marks = {x for x in all_sites if (2*x-n-p) % period in s}
        direct = {x for x in all_sites
                  if any((e+f-2*x) % period == 0 for e in a for f in second)}
        assert direct == marks
        marked += len(marks)
        sites = all_sites-marks
        if len(sites) > len(best):
            best = sites
        assert all(any((x+i*d) % period not in sites for i in range(1, k))
                   for x in sites for d in range(1, cutoff+1))
        stats["offsets"] += 1
        stats["wraps_tested"] += any(x+(k-1)*cutoff >= period for x in sites)
    assert marked <= total*len(s)
    assert len(best)*(t+1) >= total*(t+1-len(s))
    stats["positive_bounds"] += t+1 > len(s)
    # At the largest certified window length, check every placement
    # directly, even when the period repeats inside that window.
    width = (k-1)*(cutoff+1)
    count = 0
    for start in range(period):
        occupied = {x for x in range(width) if (start+x) % period in best}
        assert free(occupied, k, width)
        count += len(occupied)
        stats["windows"] += 1
    assert count == width*len(best)
    stats["multiple_period_cases"] += width > period


def separated(a, b, u, v, k, t, stats):
    """The two portions have unequal lengths and need no common ambient size."""
    b = reflect(a, b, v)
    s = sums(a, b)
    count = 0
    for p in range(t+1):
        second = {u+p+y for y in b}
        sites = a | second
        marks = {x for x in sites if 2*x-u-p in s}
        assert marks == {x for x in sites if any(2*x-e in second for e in a)}
        assert free(sites-marks, k, u+v+t)
        count += len(marks)
    assert count <= max(len(a), len(b))*len(s)
    assert ((t+1)*(len(a)+len(b)-maximum(u+v, k)-maximum(t, k))
            <= max(len(a), len(b))*len(s))
    stats["unequal_portions"] += u != v


def scale_checks(a, b, n, k, stats):
    ca, cb = len(a), len(b)
    h = len(sums(a, reflect(a, b, n)))
    assert h*h >= max(cb*len(sums(a, a)), ca*len(sums(b, b)))
    for m in range(1, min(12, (k-2)*n)+1):
        # Use the largest epsilon allowed by the premise of D43 at M.
        gap = max(0, m*(ca+cb)-2*n*maximum(m, k))
        assert n*gap**2 <= 2*h*(m*(ca+cb))**2
        stats["shorter_density_tests"] += 1
    r = maximum(n, k)
    for t in (0, 1, 3):
        q = (2*r-ca-cb+maximum(t, k))*(t+1)+r*h
        for size in range(n+1):
            for left, right in ((a, b), (b, a)):
                largest = max(sum(i <= x < i+size for x in left)
                              for i in range(n-size+1))
                end = min(sum(y < size for y in right), sum(y >= n-size for y in right))
                assert (largest-end)*(t+1) <= q
        for j in range(1, n+1):
            upper = maximum(n+(n+j-1)//j, k)
            assert j*((upper-ca+maximum(t, k))*(t+1)+r*h) >= cb*(t+1)
            stats["partition_tests"] += 1
    stats["host_pairs"] += 1


def main():
    stats = Counter()
    for k in (3, 4, 5, 6):
        for n in range(1, 6):
            assert maximum(n, k) == max(map(len, hosts(n, k)))
            for a, b in product(hosts(n, k), repeat=2):
                scale_checks(a, b, n, k, stats)
                for t in (0, 2, 2*n):
                    periodic(a, b, n, k, t, stats)
        for u in range(1, 5):
            for v in range(1, 5):
                for a, b in product(hosts(u, k), hosts(v, k)):
                    for t in (0, 1, 3):
                        separated(a, b, u, v, k, t, stats)
    # The alternating triple 4, 7, 10 survives one step past cutoff.
    n, t, p = 5, 0, 0
    a, b = {0, 4}, {2}
    period = 2*n+t
    retained = a | {n+p+x for x in b}
    assert not any((2*x-n-p) % period in sums(a, b) for x in retained)
    assert all(x % period in retained for x in (4, 7, 10))
    assert (n+t)//2 == 2
    assert stats["positive_bounds"] and stats["multiple_period_cases"]
    return stats


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run these checks without Python optimization.")
    print(json.dumps(main(), sort_keys=True))
