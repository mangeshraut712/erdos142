#!/usr/bin/env python3
"""Exact finite checks for weighted collisions, using delta=1/2."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import isqrt, lcm, prod
import json


SCALE = 10**12


@lru_cache(None)
def radical(num, den):
    """Outward integer brackets in units of 1/SCALE for sqrt(num/den)."""
    v = SCALE*SCALE*num
    lo = isqrt(v//den)
    hi = lo + int(den*lo*lo != v)
    assert den*lo*lo <= v <= den*hi*hi
    return lo,hi


def check_moments(counts):
    for N in (3,5,8,12):
        divs = [[j for j in range(1,h+1) if h%j == 0] for h in range(1,N+1)]
        for u in (2,3,4):
            upper = sum(sum(radical(1,j)[1] for j in row)**u for row in divs)
            assert upper <= N * 3**(2**u-1) * SCALE**u
            total = cap = 0
            for row in product(range(1,N+1),repeat=u):
                v = lcm(*row)
                assert prod(row)%v == 0
                if v <= N:
                    total += (N//v)*radical(1,prod(row))[1]
                    cap += N*radical(1,v**3)[1]
                counts["divisor_tuples"] += 1
            assert total <= cap <= SCALE*N*3**(2**u-1)
            counts["weighted_moments"] += 1


def classify(values,m,p):
    """Test sum_j sqrt(R(jq)^p/(j m^p)) > 1, where p=2 beta."""
    lo = hi = 0
    for j,v in enumerate(values,1):
        x,y = radical(v**p,j*m**p)
        lo += x
        hi += y
    if lo > SCALE:
        return True
    if hi <= SCALE:
        return False
    # For an equality that straddles a grid line, compare exact rationals.
    total = Fraction()
    for j,v in enumerate(values,1):
        z = Fraction(v**p,j*m**p)
        num,den = isqrt(z.numerator),isqrt(z.denominator)
        assert num*num == z.numerator and den*den == z.denominator
        total += Fraction(num,den)
    return total > 1


@lru_cache(None)
def graph_test(n,mask,q,L):
    vertices = [x for x in range(n) if mask >> x & 1]
    adj = {x:{y for y in vertices if y != x and (x-y)%q == 0
              and abs(x-y) <= 2*L*q} for x in vertices}
    e = sum(map(len,adj.values()))//2
    expectation = sum(Fraction(1,1+len(adj[x])) for x in vertices)
    s = len(vertices)
    assert expectation >= Fraction(s*s,s+2*e)

    # Exhaust the independent subsets, testing uniqueness of all translates.
    best = []
    for subset in range(1,1 << s):
        if subset.bit_count() <= len(best):
            continue
        cand = [x for i,x in enumerate(vertices) if subset >> i & 1]
        if all(adj[x].isdisjoint(cand) for x in cand):
            best = cand
    assert len(best) >= expectation
    assert len({x+j*q for x in best for j in range(L)}) == L*len(best)
    if 2*L*q >= n:
        assert len({x%q for x in best}) == len(best)
    return e,len(best)


def check_set(n,mask,m,counts):
    A = [x for x in range(n) if mask >> x & 1]
    a = len(A)
    assert 0 < a <= m
    diff = Counter(x-y for x in A for y in A)
    energy = sum(v*v for v in diff.values())
    for p in (3,4):
        # beta=3/2 or 2. Squaring removes the half powers.
        interp = (m*m)**(4-p)*energy**(p-2)
        s_upper = sum(radical(diff[h]**p,1)[1] for h in range(1,n))
        assert s_upper**2 <= SCALE**2*interp
        bad = 0
        for q in range(1,n+1):
            values = [diff[h] for h in range(q,n,q)]
            if classify(values,m,p):
                bad += 1
                counts["bad_steps"] += 1
                continue
            counts["good_steps"] += 1
            for L in range(1,n//q+1):
                U = sum(values[:2*L])
                assert U**p <= m**p * (2*L)**(p-1)
                sub = mask
                while sub:
                    if 2*sub.bit_count() >= a:
                        e,b = graph_test(n,sub,q,L)
                        assert e <= U
                        # eta=a/m and sigma=(p-1)/p in (D120).
                        assert (20*b*m)**p * L**(p-1) >= a**(2*p)
                        counts["surviving_subsets"] += 1
                    sub = (sub-1)&mask
        for u in (2,3,4):
            # (D119), after raising the finite bound to the power 2u.
            assert bad**(2*u)*m**(p*u) <= (
                interp**(u-1)*m**p*n**2*3**(2*(2**u-1)))
            counts["exception_bounds"] += 1


def check_graphs(counts):
    n = 8
    for k in (3,4,9):
        forbidden = [sum(1 << (x+j*d) for j in range(k))
                     for d in range(1,(n-1)//(k-1)+1)
                     for x in range(n-(k-1)*d)]
        free = [mask for mask in range(1,1 << n)
                if not any(mask & p == p for p in forbidden)]
        m = max(mask.bit_count() for mask in free)
        for mask in free:
            check_set(n,mask,m,counts)
    counts["distinct_graphs"] = graph_test.cache_info().currsize
    assert counts["bad_steps"] and counts["good_steps"]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization")
    counts = Counter()
    check_moments(counts)
    check_graphs(counts)
    print(json.dumps(counts,sort_keys=True))
