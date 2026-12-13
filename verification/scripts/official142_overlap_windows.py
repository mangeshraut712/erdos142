#!/usr/bin/env python3
"""Finite integer checks of overlapping windows and short signed representations."""

from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import json


@lru_cache(None)
def forbidden(n,k):
    return [sum(1 << (x+i*d) for i in range(k))
            for d in range(1,(n-1)//(k-1)+1) for x in range(n-(k-1)*d)]


def free(mask,n,k):
    return all(mask & p != p for p in forbidden(n,k))


def profile(n,k):
    out = [0]*(n+1)
    for mask in range(1 << n):
        if free(mask,n,k):
            j = mask.bit_length()
            out[j] = max(out[j],mask.bit_count())
    return out


def matching(edges):
    table = {0:0}
    for edge in edges:
        for s,number in list(table.items()):
            if not s & edge:
                table[s|edge] = max(table.get(s|edge,0),number+1)
    used = max(table,key=table.get)
    return table[used],used


def check_set(mask,n,k,r,counts):
    A = set(i for i in range(n) if mask >> i & 1)
    size = len(A)
    m = r[n]
    difference = {x-y for x in A for y in A}
    two = {x+y for x in difference for y in difference}
    three = {x+y for x in two for y in difference}
    four = {x+y for x in two for y in two}
    witnesses = defaultdict(set)
    negative = defaultdict(set)
    for x,y,b in product(A,repeat=3):
        v = x+y-2*b
        if v:
            witnesses[abs(v)].add((1 << x)|(1 << y)|(1 << b))
            negative[v].add(b)
            negative[-v].update((x,y))
    if size*5 > 4*m and size > r[(n+1)//2]:
        assert any(0 < h <= n//2 and h%2 for h in difference)
        for q in range(1,3*n//4+1):
            assert witnesses[q] or witnesses[2*q]
        assert all(z in four for z in range(-n,n+1))
        counts["four_term_coverings"] += 1

    for q in range(1,2*n):
        mu,used = matching(witnesses[q] | witnesses[2*q])
        rest = mask & ~used
        assert not rest & (rest << q)
        assert free(rest | (rest << q),n+q,k)
        assert rest.bit_count() >= size-3*mu
        for M in range(max(n,q+1),2*n+1):
            w = min(n,M-q)
            J = (n+w-1)//w
            assert r[M]*J >= (J+1)*(size-3*mu)
            for t in range(n-w+1):
                block = ((rest | (rest << q)) >> t) & ((1 << M)-1)
                source = (rest >> t) & ((1 << w)-1)
                assert block.bit_count() >= rest.bit_count()+source.bit_count()
                counts["windows"] += 1
            counts["matching_bounds"] += 1

    delta = m-size
    for u in range(-n,n+1):
        if 2*u in two:
            continue
        new = {x+u for x in A-negative[u] if 0 <= x+u < n}
        assert new.isdisjoint(A) and len(new) <= delta
        assert free(mask | sum(1 << t for t in new),n,k)
        counts["insertions"] += 1
        for s in range(-n,u):
            if 2*s in two or u-s in three:
                continue
            assert not negative[u] & negative[s]
            common = {x for x in A if 0 <= x+u < n and 0 <= x+s < n}
            assert len(common) <= 2*delta
            counts["overlap_bounds"] += 1
    for z in range(1,n+1):
        if z in three:
            continue
        for B in (1,2,3):
            heavy = {x for x in A if sum(y//B == x//B for y in A) > 2*delta}
            v = z+2*B
            assert all((x+y-z)%2 or x+y < v or x+y > 2*n-2-v
                       for x,y in product(heavy,repeat=2))
            counts["missing_sum_tests"] += 1


def check_rounding(counts):
    assert 1-F(8193,100000) > F(918,1000)
    assert F(104,123)+F(2,32) < F(91,100)
    assert F(104,123)+F(1,128)+F(2,32) < F(918,1000)
    for length in (5,7):
        S = {sum(v*3**i for i,v in enumerate(row))
             for row in product(range(2),repeat=length)}
        assert len(S) == 2**length
        assert max(S) < (256 if length == 5 else 4096)
        assert all(2*y-x not in S for x,y in product(S,repeat=2) if y>x)
    for n in range(4096,100001):
        B = (n+4095)//4096
        assert 2048*B <= n
        odd_v = n//2+2*B
        assert 3*odd_v < 2*(n-1) and 2*odd_v-n <= 4*B
        R = n//3-2*B
        assert R > 0 and n-R >= 2*(n//3)+2*B
        assert 3*((R+1)//2)-1 <= (n+1)//2
        assert n//3+B-R <= 3*B
        counts["rounding_lengths"] += 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization")
    counts = Counter()
    for k in range(3,6):
        r = profile(16,k)
        for n in range(1,9):
            for mask in range(1,1 << n):
                if free(mask,n,k):
                    check_set(mask,n,k,r,counts)
    check_rounding(counts)
    print(json.dumps(counts,sort_keys=True))
