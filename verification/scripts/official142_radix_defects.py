#!/usr/bin/env python3
"""Integer tests for digit doubling, exceptional offsets and simultaneous coverage."""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
import json


@lru_cache(None)
def progressions(n,k):
    return [tuple(a+i*d for i in range(k))
            for d in range(1,(n-1)//(k-1)+1) for a in range(n-(k-1)*d)]


def free_sets(n,k):
    """Generate all valid sets by extending the prefixes from the left."""
    ending = [[] for _ in range(n)]
    for p in progressions(n,k):
        ending[p[-1]].append(sum(1 << a for a in p[:-1]))
    stack = [(0,0)]
    while stack:
        i,mask = stack.pop()
        if i == n:
            yield mask
            continue
        stack.append((i+1,mask))
        if all(mask & b != b for b in ending[i]):
            stack.append((i+1,mask | (1 << i)))


def profile(n,k):
    peaks = [0]*(n+1)
    for mask in free_sets(n,k):
        j = mask.bit_length()
        peaks[j] = max(peaks[j],mask.bit_count())
    for i in range(n):
        peaks[i+1] = max(peaks[i+1],peaks[i])
    return peaks


def permitted(q,k):
    return {q} | {q//j+l*q for j in range(1,k) if q%j == 0
                 for l in range(-2,2) if q//j+l*q != 0}


def defects(row):
    return [row[j]-2*row[j+1]+row[j+2] for j in range(len(row)-2)]


def check_selection(n,k,a,q,r,mode,counts):
    clipped,fitted = mode == "clip",mode == "fit"
    extra = 0 if clipped or fitted else (-n)%q
    im = defaultdict(list)
    for x in a:
        if clipped and x >= n-n%q:
            continue
        u,v = divmod(x,q)
        first = 2*u*q+v
        second = first+q
        if fitted and second >= 2*n:
            second -= 2*q
        assert abs(second-first) == q
        for t in (first,second):
            assert 0 <= t < 2*n+extra
            assert (t-x)%q == 0
            assert (-2*q if fitted else -q) < t-2*x <= q
            im[t].append(x)
    left = set(a)
    picks, bad = 0,0
    for t,sources in sorted(im.items()):
        if len(sources) == 1:
            continue
        assert fitted and len(sources) == 2
        x,y = sorted(sources)
        assert y-x == q
        if x in left and y in left:
            left.difference_update((x,y))
            picks += 1
            bad += 1
            counts["selected_collisions"] += 1
    kept = {}
    for t,sources in im.items():
        remaining = left.intersection(sources)
        assert len(remaining) <= 1
        if remaining:
            kept[t] = remaining.pop()
    for p in progressions(2*n+extra,k):
        if not all(t in kept for t in p):
            continue
        row = [kept[t] for t in p]
        h = defects(row)
        assert any(h) and all(w%q == 0 for w in h)
        assert max(map(abs,h)) <= (2*q if fitted else q)
        if set(row) <= left:
            if len(set(row)) < k:
                j = q//(p[1]-p[0])
                assert 1 <= j < k and j*(p[1]-p[0]) == q
                assert any(y-x in permitted(q,k) for x,y in zip(row,row[1:]))
                counts["selected_repeats"] += 1
                bad += 1
            else:
                counts["selected_distinct"] += 1
            left.difference_update(row)
            picks += 1
    rest = {t for t,x in kept.items() if x in left}
    assert all(not rest.issuperset(p) for p in progressions(2*n+extra,k))
    assert len(rest) <= r[2*n]+r[extra]
    cost = 2*r[n%q] if clipped else r[extra]
    assert 2*k*picks >= 2*len(a)-r[2*n]-cost
    counts["selections"] += 1
    return bad


def check_sources(n,k,r,counts):
    for mask in free_sets(n,k):
        a = {i for i in range(n) if mask >> i & 1}
        diff = Counter(x-y for x in a for y in a)
        energy = sum(h*h for h in diff.values())
        bad2 = 0
        for q in range(1,2*n+1):
            modes = ["full","clip"] + (["fit"] if q <= n else [])
            b = max(check_selection(n,k,a,q,r,mode,counts) for mode in modes)
            assert b <= sum(diff[x] for x in permitted(q,k))
            bad2 += b*b
            if 2*len(a) > r[2*n]:
                counts["positive_deficit_offsets"] += 1
        assert bad2 <= (4*k)**2 * energy
        counts["energy_bounds"] += 1


def check_small_groups(counts):
    # Two disjoint subsets of one actual three-term-free set cover all
    # prescribed defects at N=14, with a one-site tolerance near multiples.
    n = 14
    groups = ({1,4,12,13},{0,3,9,10})
    a = set.union(*groups)
    assert sum(map(len,groups)) == len(a) and all(0 <= x < n for x in a)
    assert all(not a.issuperset(p) for p in progressions(n,3))
    assert profile(n,3)[n] == len(a)
    for c in groups:
        v = {abs(x+z-2*y) for x,y,z in product(c,repeat=3)}
        for q in range(1,n+2):
            if min(abs(n-q*j) for j in range(1,n+1)) <= 1:
                assert q in v
            if q <= n:
                assert {q,2*q} & v
        counts["simultaneous_groups"] += 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization")
    counts = Counter()
    for k in range(3,6):
        r = profile(16,k)
        for n in range(1,9):
            check_sources(n,k,r,counts)
    check_small_groups(counts)
    print(json.dumps(counts,sort_keys=True))
