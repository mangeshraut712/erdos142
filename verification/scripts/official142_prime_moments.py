#!/usr/bin/env python3
"""Finite exact tests of residue increments, prime moments and harmonic sums."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod
import json


def factors(j):
    p = 2
    while j > 1:
        while j%p == 0:
            yield p
            j //= p
        p += 1


def check_residues(A,K,counts):
    a = len(A)
    occ = {j:Counter(x%j for x in A) for j in range(1,K+1)}
    # Integer units of a^(-2).
    R = {j:j*sum(c*c for c in occ[j].values()) for j in occ}
    exact = sum(F(R[j],j) for j in R)
    assert R[1] == a*a
    pairs = sum(1 for x in A for y in A for j in R if x>y and (x-y)%j == 0)
    assert exact == K*a+2*pairs
    seen = Counter()
    for j in R:
        u = 1
        total = a*a
        for p in factors(j):
            d = R[u*p]-R[u]
            assert d == sum(u*p*occ[u*p][x%(u*p)]-u*occ[u][x%u] for x in A)
            assert d >= 0 and max(factors(u),default=1) <= p
            seen[u,p] += F(1,j)
            total += d
            u *= p
            counts["increments"] += 1
        assert total == R[j]
    harmonic = sum(F(1,j) for j in R)
    rhs = a*a
    for (u,p),weight in seen.items():
        assert weight <= harmonic/(u*p)
        rhs += F(R[u*p]-R[u],u*p)
    assert exact <= harmonic*rhs
    counts["collision_and_harmonic_identities"] += 1


def check_period(A,N,u,primes,t,counts):
    # f_p in units of 1/|A|.
    occ = {j:Counter(x%j for x in A) for j in [u]+[u*p for p in primes]}
    def f(p,x):
        return u*p*occ[u*p][x%(u*p)]-u*occ[u][x%u]
    J = len(primes)
    M = max(abs(f(p,x)) for p in primes for x in range(u*p))
    aggregate = sum(sum(f(p,x) for p in primes)**(2*t) for x in range(N))
    total = survivors = 0
    cap = 0
    for row in product(primes,repeat=2*t):
        period = u*prod(set(row))
        cap = max(cap,period)
        values = [prod(f(p,x) for p in row) for x in range(period)]
        if any(n == 1 for n in Counter(row).values()):
            assert all(sum(values[b::u]) == 0 for b in range(u))
            counts["singleton_cancellations"] += 1
            if any(u%p == 0 for p in row):
                counts["including_dividing_primes"] += 1
        else:
            survivors += 1
        full,rest = divmod(N,period)
        observed = full*sum(values)+sum(values[:rest])
        assert abs(period*observed-N*sum(values)) <= 2*period**2*M**(2*t)
        total += observed
    assert total == aggregate
    assert survivors <= J**t*t**(2*t)
    assert total <= M**(2*t)*(N*J**t*t**(2*t)+2*cap*J**(2*t))
    counts["expanded_moments"] += 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization")
    counts = Counter()
    for mask in range(1,1 << 8):
        A = [i for i in range(8) if mask >> i & 1]
        check_residues(A,24,counts)
    for N in (193,254):
        A = [x for x in range(N) if (x*x+7*x+3)%23 <= 6 or x%15 == 0]
        for u in (1,2,3,6):
            for t in (1,2):
                check_period(A,N,u,[2,3,5],t,counts)
    print(json.dumps(counts,sort_keys=True))
