#!/usr/bin/env python3
"""Integer and rational checks for the uniform enlargement inequalities."""

from collections import Counter
from fractions import Fraction as F
from math import ceil
import json


def depth(t):
    h = 0
    while 2**h < t:
        h += 1
    return h


def theta(k, t):
    return t*F(k-2, k-1)**depth(t)-F(1, k-1)


def check_certificate(counts):
    w = Counter()
    for i, j, a in [(68,16,8),(69,15,8),(74,10,8),(75,9,8),(72,12,12)]:
        w[i] += a
        w[j] += a
        w[i+j] -= a
    for i,j,h,a in [
        (9,9,3,4),(12,10,4,4),(26,21,9,4),(10,10,4,2),
        (24,24,8,1),(15,12,5,8),(32,16,8,8),
        (74,69,25,8),(75,68,25,8),(72,72,24,6),(84,56,28,13),
    ]:
        assert ceil(F(i,h))+ceil(F(j,h)) <= 6
        w[i+j+h] += a
        w[i] -= a
        w[j] -= a
        counts["packing_terms"] += 1
    assert {i:x for i,x in w.items() if x} == {168:35,84:-57}
    z = F(7,4)
    assert z**3-2*z**2+z-1 < 0
    # An entirely finite witness for l in (D77). In base 2**19 use
    # 36 digits in [0,2**18) and retain a largest squared-norm level.
    a, digits = 18, 36
    n = 1 << ((a+1)*digits)
    level_count = 1+digits*((1 << a)-1)**2
    lower = ((1 << (a*digits))+level_count-1)//level_count
    l = 0
    while 3**l < 2*n:
        l += 1
    phi_upper = F(161804,100000)
    assert phi_upper*phi_upper > phi_upper+1
    assert l == 433 and 2*n <= 3**l
    assert F(1 << (a*digits),level_count) > phi_upper**(2*l)
    assert lower > phi_upper**(2*l)
    counts["golden_witness_depth"] = l


def profiles(k, n):
    """Compute the actual r_k prefix table without LP or asymptotics."""
    free = [0]
    R = [0]
    for end in range(n):
        masks = [sum(1 << (end-j*h) for j in range(1,k))
                 for h in range(1,end//(k-1)+1)]
        free = free + [bits | (1 << end) for bits in free
                       if not any(bits & mask == mask for mask in masks)]
        R.append(max(bits.bit_count() for bits in free))
    return R


def value(R, x):
    n = int(x)
    if x == n:
        return F(R[n])
    return R[n]+(x-n)*(R[n+1]-R[n])


def check_profiles(counts):
    for k in range(3, 11):
        seq = profiles(k,16)
        for i in range(1, 65):
            x = F(i,4)
            for j in range(1, i+1):
                z = F(j,4)
                assert value(seq,z) <= (z/x+F(1,k-1))*value(seq,x)
                assert value(seq,x) >= theta(k,x/z)*value(seq,z)
                counts["rational_scalings"] += 1
                if 2*z <= x:
                    bound = 1-1/(1+theta(k,(x-z)/z))
                    assert value(seq,x-z) >= bound*value(seq,x)
                    counts["shrinks"] += 1
            if 2*x <= 16:
                a, b = value(seq, x), value(seq, 2*x)
                if k >= 4:
                    assert b >= (2-1/(1+theta(k,F(k//2-1))))*a
                if k >= 6:
                    assert b*b > a*b+a*a
                if k >= 7:
                    assert 35*b >= 57*a
                counts["doublings"] += 1


def check_scales(counts):
    for k in range(3, 400):
        for j in range(1,k):
            u = F(j+1,j)
            v = F(j+1,k-1)
            z = u/(k-1)
            if 2*v <= 1:
                assert ceil(1/z)+ceil((F(1,j)-z)/z) <= k-1
                t = 1/v-1
                a = theta(k,t)
                actual = (1+F(1,j)*(1-1/(1+a)))/u
                h = depth(t)
                assert t >= a >= t*(1-F(h,k-1))-F(1,k-1)
                assert actual >= 1-F(1,k-1-max(1,h))
                counts["scale_bounds"] += 1
            elif j < k-1:
                coeff = max(F(0), 1-v-F(1,k-1))
                assert (1+coeff/j)/u >= 1-F(1,k-1)-F(2,(k-1)**2)
                counts["short_enlargements"] += 1
            assert k/u <= k-1 and F(k-1,k) == (k-1)/(u*(k/u))
            N = j*ceil(F(k,j+1))
            M = u*N
            if k > j*(j+1):
                assert N < k <= M < 2*k-1 and M.denominator == 1
                assert M-k <= k-1
                assert 0 <= F(1,k)-1/M <= F(j,k*k)
                counts["upper_examples"] += 1


if __name__ == "__main__":
    counts = Counter()
    check_certificate(counts)
    check_profiles(counts)
    check_scales(counts)
    print(json.dumps(counts, sort_keys=True))
