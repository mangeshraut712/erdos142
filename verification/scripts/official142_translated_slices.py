#!/usr/bin/env python3
"""Exact checks for the three translated slices and the doubling argument."""

from collections import Counter
from itertools import product
import json


def placement(n, x, y, u):
    d = n // 2
    return (0 < x <= u < n and 0 < y < n
            and x + max(x, y) <= d + 1
            and y + max(y, n - u) <= d + u + 1)


def check_lengths(n, counts):
    d, e = n // 2, (n + 1) // 2
    x, y = d // 2, e // 2
    u = (e + y) // 2
    a = max(1, u // 2)
    v = d + 1 - a
    t = (e + v) // 2
    b = t // 2
    h = 2*b + a - 1
    assert 1 <= x <= y <= u <= d
    assert 1 <= a <= x and max(2, y) <= v <= d
    assert max(u, v) <= t <= e and a <= b <= d
    assert 5*a <= 2*e + 4 <= 3*d + 7 - e
    assert h <= min(n-v, 2*v+1)

    # Collect coefficients of the nonnegative differences in 11M - 13m.
    w = Counter()
    for X, Y, U, scale in [(x,y,u,2),(a,v,t,1)]:
        assert placement(n, X, Y, U)
        w[2*n] += scale
        w[n] -= 3*scale
        for i in (n-X, n-Y, U):
            w[i] += scale
    for i, j, q, scale in [
        (n-x,d,2*n,2), (n-y,e,2*n,2), (n-a,u,2*n,2),
        (n-b,t,2*n,1), (n-v,h,2*n,1), (a,b,h,1)
    ]:
        assert min(i,j) >= 1 and i+j+max(i,j)-1 <= q
        w[q] += scale
        w[i] -= scale
        w[j] -= scale
    for i, j, scale in [(d,e,2), (a,n-a,1), (b,n-b,1)]:
        assert i+j == n
        w[i] += scale
        w[j] += scale
        w[n] -= scale
    assert {i:c for i,c in w.items() if c} == {n:-13, 2*n:11}
    counts["doubling_certificates"] += 1


def progressions(n, k):
    for step in range(1, (n-1)//(k-1)+1):
        for i in range(n-(k-1)*step):
            yield tuple(range(i, i+k*step, step))


def mask(sites):
    return sum(1 << i for i in sites)


def check_lifts(n, counts):
    d = n // 2
    triples = list(progressions(2*n, 3))
    for x, y, u in product(range(1, n), repeat=3):
        if not placement(n,x,y,u):
            continue
        labels = [None]*(2*n)
        for l, r, j in [(0,x,0), (0,y,1), (u,n,2)]:
            for i in range(l,r):
                assert labels[i+d*j] is None
                labels[i+d*j] = j
        for p in triples:
            rows = [labels[i] for i in p]
            if None in rows or len(set(rows)) == 1:
                continue
            assert rows == [0,1,2]
            a, b, c = [i-d*j for i,j in zip(p,rows)]
            assert 0 <= a < b < c < n and a+c == 2*b
            counts["crossing_triples_lifted"] += 1
        counts["all_valid_placements"] += 1


def check_sources(n, k, counts):
    forbidden = [mask(t) for t in progressions(n,k)]
    forbidden2 = [mask(t) for t in progressions(2*n,k)]
    sources = [s for s in range(1 << n) if all(s & p != p for p in forbidden)]
    d = n // 2
    for x, y, u in product(range(1,n),repeat=3):
        if not placement(n,x,y,u):
            continue
        for s in sources:
            left = s & ((1 << x)-1)
            middle = s & ((1 << y)-1)
            right = s & ~((1 << u)-1)
            union = left | (middle << d) | (right << (2*d))
            assert union < 1 << (2*n)
            assert union.bit_count() == sum(v.bit_count() for v in (left,middle,right))
            assert all(union & p != p for p in forbidden2)
            counts["source_unions"] += 1


if __name__ == "__main__":
    counts = Counter()
    for n,s in enumerate([(0,1),(0,1,3),(0,1,3,4)],1):
        assert max(s) < 2*n and 11*len(s) >= 13*n
        assert all(not set(p).issubset(s) for p in progressions(2*n,3))
    for n in range(4,10004):
        check_lengths(n,counts)
    for n in range(2,26):
        check_lifts(n,counts)
    for n in range(2,10):
        for k in range(3,6):
            check_sources(n,k,counts)
    print(json.dumps(counts,sort_keys=True))
