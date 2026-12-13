#!/usr/bin/env python3
"""Exact finite checks for guarded sampling, translated terms and divisor moments."""

from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import lcm
import json


@lru_cache(None)
def progressions(n,k):
    return [tuple(a+i*d for i in range(k))
            for d in range(1,(n-1)//(k-1)+1) for a in range(n-(k-1)*d)]


@lru_cache(None)
def progression_masks(n,k):
    return [sum(1 << x for x in row) for row in progressions(n,k)]


def count(mask,n,k):
    return sum(mask & row == row for row in progression_masks(n,k))


@lru_cache(None)
def r(n,k):
    return max(mask.bit_count() for mask in range(1 << n) if not count(mask,n,k))


def check_arcs(k,counts):
    # Exactly H sites in each arc. When k-1 divides H, the uniform
    # discrete first two phases give the same probability as the integral.
    for s in range(1,9):
        for mask in range(1 << s):
            if count(mask,s,k):
                continue
            H = 2*(k-1)
            G = (4*s-2)*H
            labels = {2*z*H+i:z for z in range(s) if mask >> z & 1
                      for i in range(H)}
            survivors = 0
            for a in labels:
                for b in labels:
                    row = [(a+j*(b-a)) % G for j in range(k)]
                    if all(x in labels for x in row):
                        assert len({labels[x] for x in row}) == 1
                        assert row == [a+j*(b-a) for j in range(k)]
                        survivors += 1
            assert survivors*(k-1) == mask.bit_count()*H**2
            counts["guarded_label_sets"] += 1
            counts["surviving_phase_pairs"] += survivors


def check_sampling(k,counts):
    for M in range(1,12):
        cap = r(M,k)
        for mask in range(1 << M):
            n,P = mask.bit_count(),count(mask,M,k)
            for s in range(1,11):
                den = 4*s-2
                assert cap*den**2*(k-1) >= r(s,k)*(n*den*(k-1)-P)
                counts["sampling_bounds"] += 1


def check_lifts(k,counts):
    for n in range(2,9):
        for mask in range(1 << n):
            if count(mask,n,k):
                continue
            A = [x for x in range(n) if mask >> x & 1]
            diffs = Counter(x-y for x in A for y in A if x>y)
            for L in range(2,5):
                for q in range(1,n+1):
                    if any(diffs[j*q] for j in range(1,2*L+1)):
                        continue
                    M = n+(L-1)*q
                    sites = {a+j*q:(a,j) for a in A for j in range(L)}
                    assert len(sites) == L*len(A)
                    modular = 2*L*q >= n
                    if modular:
                        assert len({x%q for x in A}) == len(A)
                    seen = defaultdict(set)
                    total,repeated = 0,0
                    for row in progressions(M,k):
                        if not all(x in sites for x in row):
                            continue
                        total += 1
                        sources, shifts = zip(*(sites[x] for x in row))
                        residues = tuple(a%q for a in sources)
                        key = residues if modular else sources
                        if len(set(key)) < k:
                            repeated += 1
                            i = next(i for i in range(1,k) if key[i] in key[:i])
                            gap = row[i]-row[key.index(key[i])]
                            assert gap%q == 0 and 1 <= gap//q < (3*L if modular else L)
                            continue
                        assert len(set(sources)) == k
                        steps = [sources[i]+sources[i+2]-2*sources[i+1]
                                 for i in range(k-2)]
                        assert any(steps)
                        assert all(v == -q*(shifts[i]+shifts[i+2]-2*shifts[i+1])
                                   for i,v in enumerate(steps))
                        assert key not in seen[shifts]
                        seen[shifts].add(key)
                        counts["solutions"] += 1
                        if modular:
                            counts["distinct_modular_solutions"] += 1
                    assert repeated <= (k-1)*(3*L if modular else L-1)*len(sites)
                    best = max(map(len,seen.values()), default=0)
                    assert total == repeated+sum(map(len,seen.values()))
                    assert L**k*best >= total-repeated
                    counts["lift_instances"] += 1
                    counts["excluded_progressions"] += repeated


def check_short_steps(k,counts):
    # All source residues can agree for q < N/(2L). Test distinct
    # integer sources without imposing distinct residues in that range.
    for q in range(1,5):
        for L in range(2,6):
            delta = 3*L*q
            for t in range(1,L):
                A = [i*delta for i in range(k)]
                A[-1] -= t*q
                n = A[-1]+1
                assert A[-1]-A[-2] > 2*L*q
                assert 2*L*q < n and len({x%q for x in A}) == 1
                assert len(set(y-x for x,y in zip(A,A[1:]))) > 1
                images = {x+j*q:(x,j) for x in A for j in range(L)}
                assert len(images) == k*L
                row = [i*delta for i in range(k)]
                pairs = [images[x] for x in row]
                assert [x for x,j in pairs] == A
                assert [j for x,j in pairs] == [0]*(k-1)+[t]
                counts["single_residue_solutions"] += 1


def factor_code(row):
    """Recover the exact factors indexed by the nonempty subsets."""
    rest = lcm(*row)
    code = [1]*((1 << len(row))-1)
    prime = 2
    while rest > 1:
        power = 1
        while rest%prime == 0:
            power *= prime
            bits = sum(1 << i for i,x in enumerate(row) if x%power == 0)
            assert bits
            code[bits-1] *= prime
            rest //= prime
        prime += 1
    for i,x in enumerate(row):
        prod = 1
        for j,c in enumerate(code,1):
            if j >> i & 1:
                prod *= c
        assert prod == x
    return tuple(code)


def check_moments(counts):
    n = 137
    for u in range(1,5):
        for K in range(1,8):
            codes = set()
            moments = 0
            harmonic = Fraction(0)
            for row in product(range(1,K+1),repeat=u):
                code = factor_code(row)
                assert code not in codes
                codes.add(code)
                v = lcm(*row)
                prod = 1
                for x in code:
                    prod *= x
                assert prod == v
                moments += n//v
                harmonic += Fraction(1,v)
                counts["factor_encodings"] += 1
            tau = [sum(h%j == 0 for j in range(1,K+1)) for h in range(1,n+1)]
            assert moments == sum(t**u for t in tau) <= n*harmonic
            H = sum(Fraction(1,x) for x in range(1,K**u+1))
            assert harmonic <= H**((1 << u)-1)
            counts["divisor_moments"] += 1
            for modulus in range(2,9):
                A = [a for a in range(n) if (a*a+3*a)%modulus <= 1]
                m = len(A)
                diffs = Counter(x-y for x in A for y in A if x>y)
                total = sum(diffs[j*q] for j in range(1,K+1) for q in range(1,n+1))
                assert total == sum(diffs[h]*tau[h-1] for h in range(1,n+1))
                assert total**u <= m**(2*u-1) * moments
                counts["weighted_bounds"] += 1


def check_progression_caps(k,counts):
    for n in range(1,12):
        m = r(n,k)
        for j in range(4,n+1):
            length = (n+j-1)//j
            assert 2*(j//4)*length <= n
            assert r(length,k)*r(j//4,k) <= m
            counts["product_caps"] += 1
        for mask in range(1 << n):
            if count(mask,n,k):
                continue
            sites = [x for x in range(n) if mask >> x & 1]
            diffs = Counter(x-y for x in sites for y in sites if x>y)
            for L in range(1,n+1):
                total = sum(diffs[j*q] for j in range(1,2*L+1)
                            for q in range(1,n//L+1))
                assert total <= 2*L*m*r(n//L,k)
                counts["local_caps"] += 1
            total,cap = 0,0
            for j in range(1,n+1):
                total += sum(diffs[j*q] for q in range(1,1+n//j))
                cap += m*r((n+j-1)//j,k)
                assert total <= cap
                counts["global_caps"] += 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization")
    counts = Counter()
    for k in range(3,6):
        check_arcs(k,counts)
        check_sampling(k,counts)
        check_lifts(k,counts)
        check_short_steps(k,counts)
        check_progression_caps(k,counts)
    check_moments(counts)
    print(json.dumps(counts,sort_keys=True))
