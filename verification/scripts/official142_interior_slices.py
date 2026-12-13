#!/usr/bin/env python3
"""Exact certificate for the doubling inequality using interior slices."""

from collections import Counter
from itertools import product
import json


INDICES = (10,24,25,26,28,32,36,39,40,48,50,52,56)
SHIFTS = {10:76, 25:48, 40:104, 52:84}


def lengths(n):
    return {i:(n*i+SHIFTS.get(i,64))//128 for i in INDICES}


def rows(n):
    l = lengths(n)
    placements = [
        (20,l[32],0,l[32],l[48]),
        (3,l[28],0,l[36],l[50]),
        (1,l[25],0,l[39],l[52]),
        (5,l[24],0,l[40],l[52]),
        (4,l[36],l[10],l[48],l[56]),
        (4,l[48],l[36],n-l[40],n-l[52]),
    ]
    pairs = [
        (40,n-l[32],(n+1)//2),
        (12,n-l[24],l[48]),
        (3,n-l[25],l[50]),
        (2,n-l[26],l[52]),
        (4,n-l[28],l[56]),
        (3,n-l[36],3*l[24]-1),
        (1,n-l[39],3*l[26]-1),
        (1,n-l[40],2*l[28]+l[24]-1),
        (1,9*l[10]-4,3*l[25]-1),
    ]
    return placements, pairs


def slacks(n):
    d = n//2
    l = lengths(n)
    triples, pairs = rows(n)
    for i in INDICES:
        yield l[i]-1
        yield n-l[i]-1
    yield l[28]-l[24]
    for _,x,b,y,u in triples:
        yield from (x-1,u-x,n-u-1,b,y-b-1,n-y)
        yield d+b+1-2*x
        yield d+b+1-x-(y-b)
        yield d+u+1-y-(y-b)
        yield d+u+1-y-(n-u)
    for _,i,j in pairs:
        yield from (i-1,j-1,2*n+1-2*i-j,2*n+1-i-2*j)


def certificate(n,counts):
    """Combine the actual integer lengths and their labeled coefficients."""
    l = lengths(n)
    triples, pairs = rows(n)
    w = Counter()

    def difference(scale, positive, negative):
        for i in positive:
            w[i] += scale
        for i in negative:
            w[i] -= scale

    # Cancel F(s) against F(n-s) before using either population bound.
    # Track the orientation even when distinct nominal lengths coincide.
    def F(i):
        return ("F",i)
    for q,x,b,y,u in triples:
        difference(q, [2*n,F(b),F(u)], [F(x),F(y),n])
    # The equality F(0)=0 and the reflection identities hold for signed scales.
    del w[F(0)]
    for i,q in [(40,4),(52,-4)]:
        difference(q, [F(l[i]),F(n-l[i])], [n])
    for i,q in [(32,40),(28,3),(36,3),(25,1),(39,1),(24,5),(40,1)]:
        difference(q, [F(l[i]),n-l[i]], [n])
    for i,q in [(48,12),(50,3),(52,2),(56,4),(10,4)]:
        difference(q, [l[i]], [F(l[i])])
    assert all(v == 0 for i,v in w.items() if isinstance(i,tuple))
    assert sum(q for q,*_ in triples) == 37
    assert sum(q for q,*_ in pairs) == 67
    for q,i,j in pairs:
        difference(q,[2*n],[i,j])
    for i,q in [(24,3),(26,1),(25,1),(10,2)]:
        difference(q,[3*l[i]-1],[l[i],l[i]])
    difference(1,[9*l[10]-4],[3*l[10]-1]*2)
    difference(1,[2*l[28]+l[24]-1],[l[28],l[24]])
    for i,q in [(24,7),(25,2),(26,2),(28,1)]:
        difference(q,[l[i],n-l[i]],[n])
    difference(20,[(n+1)//2]*2,[n])
    assert {i:v for i,v in w.items() if v} == {2*n:104,n:-123}
    counts["coefficient_checks"] += 1


def verify_small_lifts(n,counts):
    d = n//2
    for x,b,y,u in product(range(n+1),repeat=4):
        if not (0 < x <= u < n and 0 <= b < y <= n):
            continue
        if x+max(x,y-b) > d+b+1 or y+max(y-b,n-u) > d+u+1:
            continue
        sites = {}
        for row,left,right in [(0,0,x),(1,b,y),(2,u,n)]:
            for a in range(left,right):
                t = row*d+a
                assert t not in sites and 0 <= t < 2*n
                sites[t] = (row,a)
        for a in sites:
            for b0 in sites:
                c = 2*b0-a
                if a >= b0 or c not in sites:
                    continue
                labels, preimages = zip(*(sites[t] for t in (a,b0,c)))
                if len(set(labels)) == 1:
                    continue
                assert labels == (0,1,2)
                i,j,k = preimages
                assert i < j < k and i+k == 2*j
                counts["mixed_triples"] += 1
        counts["tested_placements"] += 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization")
    counts = Counter()
    for n in range(6,134):
        first = list(slacks(n))
        next_period = list(slacks(n+128))
        assert min(first) >= 0
        assert len(first) == len(next_period)
        assert all(x <= y for x,y in zip(first,next_period))
        counts["residues"] += 1
        counts["affine_slacks"] += len(first)
        certificate(n,counts)
        certificate(n+128,counts)
    for n in range(2,18):
        verify_small_lifts(n,counts)
    for m in range(1,6):
        assert 104*((13*m+10)//11) >= 123*m
    assert 123*11-104*13 == 1
    print(json.dumps(counts,sort_keys=True))
