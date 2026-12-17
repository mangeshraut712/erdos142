#!/usr/bin/env python3
"""Exact checks for UNIFORM.tex. Uses no numeric approximations."""
from fractions import Fraction as Q
from itertools import combinations
from math import factorial, isqrt, prod
from random import Random
import json


def mean(xs):
    a = list(xs)
    return sum(a, Q(0))/len(a)


def cyclic(n):
    rng = Random(8841+n)
    N = range(n)
    cases = 0
    for size in range(1, n+1):
        for S in combinations(N, size):
            f = [Q(n, size) if i in S else Q(0) for i in N]
            raw = [rng.randint(0, 10) for i in N]
            raw[0] += 1
            p = [Q(a, sum(raw)) for a in raw]
            F = [sum(p[i]*f[(2*x+i)%n] for i in N) for x in N]
            J = [[mean(f[(2*z-i)%n]*f[(x+z)%n] for z in N) for x in N] for i in N]
            C = [sum(p[i]*f[(2*z-i)%n] for i in N)/n for z in N]
            G = [sum(C[z]*f[(x+z)%n] for z in N) for x in N]
            assert sum(C) == 1
            assert all(mean((v-1)**4 for v in j) == mean((v-1)**4 for v in J[0]) for j in J)
            assert all(sum(p[i]*J[i][x] for i in N) == G[x] for x in N)
            dif = sum(p[i]*mean(F[x]**2*(J[i][x]-G[x])**2 for x in N) for i in N)
            rawdif = sum(p[i]*mean(F[x]**2*(J[i][x]-1)**2 for x in N) for i in N)
            assert dif + mean(F[x]**2*(G[x]-1)**2 for x in N) == rawdif
            K = [mean(f[x]*f[(x+t)%n] for x in N) for t in N]
            assert mean(K) == 1
            for m in range(1,8):
                assert mean((a-1)**m for a in K) >= 0
            assert mean((a-1)**4 for a in J[0]) <= mean((a-1)**4 for a in K)
            for r in (2,4):
                b = mean(v**r for v in F)
                d = [mean(F[x]**(r-1)*f[(2*x+i)%n] for x in N)/b for i in N]
                assert sum(p[i]*d[i] for i in N) == 1
                for i in N:
                    for j in N:
                        a = mean(F[x]**(r-2)*f[(2*x+i)%n]*f[(2*x+j)%n] for x in N)/b
                        c = mean(F[x]**(r-2)*(f[(2*x+i)%n]-F[x])*(f[(2*x+j)%n]-F[x])
                                 for x in N)/b
                        assert a == c + d[i] + d[j]-1
            cases += 1
    return cases


def constants():
    # Certified exponential comparisons by exp(-x) >= 1-x, and
    # exp(x) <= 1/(1-x) on 0 <= x < 1.
    assert 6*Q(101, 100)**2*12/200 < Q(37,100)
    assert 4*Q(101,100)/(200*16) < Q(1,100)
    assert Q(1,1)/(1-Q(39,100)) < 2
    assert Q(99,100)**2*(1-Q(1,5))/2 > Q(38,100)
    assert Q(38,100)-Q(1,16*2**20) > Q(1,3)
    assert (1-Q(36,200*16**2))/3 >= Q(1,4)
    assert Q(1,199)**2 <= Q(1,12500)
    scales = 0
    for s in range(4, 102, 2):
        for k in (16,17,32,127,1979):
            rhs = prod(Q(k*isqrt(2*i),4) for i in range(1,s//2))
            assert rhs**2 >= (Q(k,8)**2*2)**(s//2-1)*factorial(s//2-1)
            assert rhs <= (k*s)**(s//2)
            for L in (1, 2, 4, 12, 4100):
                q = 10*L
                J = 200*k*k*L*L
                for r in range(2,s,2):
                    a = k*isqrt(r)
                    N = a*q+1
                    assert N%2 == 1 and N*100 <= 101*a*q
                    assert 3*N*L <= s*J//2
                    assert Q(6*N*N*L,q*r*J) + Q(4*N,q*r*J) < Q(38,100)
                    # N / q * exp(-2NL) <= N/(q 2^N) <= 1/(q N)
                    # since N >= 4 and 2^N >= N^2.
                    assert N >= 4 and q*N > 100
                    scales += 1
    return scales


if __name__ == '__main__':
    print(json.dumps(dict(status="passed", cyclic_models=sum(cyclic(n) for n in (3,5,7)),
                          parameter_checks=constants()), indent=2))
