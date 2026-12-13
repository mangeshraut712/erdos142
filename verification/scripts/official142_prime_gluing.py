#!/usr/bin/env python3
"""Exact local checks for the prime gluing and uniform enlargement bounds."""
from fractions import Fraction as F
from math import isqrt
import json


def check_primes():
    tab = [False, False] + [True] * 4095
    for p in range(2, 65):
        if tab[p]:
            for j in range(p*p, len(tab), p):
                tab[j] = False
    choices = []
    for n in range(1, 2048):
        p = next(m for m in range(2*n, n, -1) if tab[m])
        assert (p-n)**2*(2*n+1) > n*n
        choices.append(p)
    n = 2048
    assert isqrt(n)+1 == 46 and isqrt(2*n) == 64
    assert 2*n == 2**12 and 2*n+1 < 2**13
    assert 3*(12*(64+46)+13) < 2*n
    return choices


def C(t, k, p):
    return t*(p-1)/(p+t/(k-1))


def check_scales(primes):
    scales = strict = 0
    for k in range(4, 401):
        p = primes[k//2-1]
        assert k < 2*p <= 2*k
        for j in range(1, k-1):
            t = F(k-2-j, j+1)
            assert 0 <= t < p
            assert C(t,k,p) >= t*(1-F(3,k))
            loss = 1/((j+1)*(1+C(t,k,p)))
            assert loss <= F(k,(k-1)*(k-3))
            scales += 1
        q = 1 << (k.bit_length()-1)
        if k >= q+2:
            n = q//2
            p = primes[n-1]
            delta = p-n
            y = C(F(n,delta), k, p)
            assert delta**2*(k-1) > n*n
            assert y > F(n-1,delta)
            a = (p-1)*y/(1+y)
            assert a > n-1 and 2-1/(1+a) > 2-F(2,q)
            strict += 1
    return scales, strict


def check_small():
    tests = 0
    for k in range(3,11):
        r = [0]
        free = [0]
        for pos in range(16):
            masks = [sum(1 << (pos-i*d) for i in range(1,k))
                     for d in range(1,pos//(k-1)+1)]
            free += [x | (1 << pos) for x in free
                     if all(x & mask != mask for mask in masks)]
            r.append(max(x.bit_count() for x in free))

        def R(u):
            a = int(u)
            if a == u:
                return F(r[a])
            return r[a]+(u-a)*(r[a+1]-r[a])

        for i in range(1,65):
            x = F(i,4)
            for j in range(1,65):
                z = F(j,4)
                assert R(z)*(x+z/(k-1)) >= z*R(x)
                tests += 1
            for p in range(2,k+1):
                if p*x <= 16 and all(p%d for d in range(2,p)):
                    assert R(p*x) >= (p-1)*R(x)
            if 2*x <= 16:
                q = 1 << (k.bit_length()-1)
                if k > q and (k != q+1 or all(k%d for d in range(2,k))):
                    assert q*R(2*x) > (2*q-2)*R(x)
                if k in (3,5):
                    m = k-1
                    if m*x <= 16:
                        D = R(m*x)-(m-1)*R(x)
                        assert D >= R(m*x/k)-(m-1)*R(x/k) >= 0
                        assert m*R(x/k) >= R(x)-D
    return tests


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    primes = check_primes()
    scales, strict = check_scales(primes)
    print(json.dumps(dict(prime_intervals=len(primes), enlargement_scales=scales,
                          strict_doublings=strict, periodic_checks=check_small()),
                     sort_keys=True))
