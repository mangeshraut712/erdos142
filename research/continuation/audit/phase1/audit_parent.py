#!/usr/bin/env python3
"""Directed finite arithmetic checks for the independent parent audit.
Logarithm endpoints are certified rational intervals from the atanh series.
"""
from itertools import product
from fractions import Fraction as F
from random import Random
from functools import lru_cache
import json

UNIT = 10**13


def atanh_bounds(x):
    assert 1 <= x <= 2
    u = (x-1)/(x+1)
    # log x = 2 * sum u^(2i+1)/(2i+1), with 0 <= u <= 1/3
    val = 2*sum(u**(2*i+1)/(2*i+1) for i in range(16))
    return val, val+3*u**33/33


LO2, HI2 = atanh_bounds(F(2))


@lru_cache(maxsize=10000)
def logs(x):
    assert x > 0
    k = x.numerator.bit_length()-x.denominator.bit_length()
    r = x*F(2)**(-k)
    if r < 1:
        k -= 1
        r *= 2
    a,b = atanh_bounds(r)
    a += min(k*LO2,k*HI2)
    b += max(k*LO2,k*HI2)
    return F(a*UNIT//1,UNIT), -F((-b)*UNIT//1,UNIT)


def normalize(xs):
    return tuple(F(x,sum(xs)) for x in xs)


def conv(f,p):
    n = len(f)
    return tuple(sum(w*f[(x-y)%n] for y,w in enumerate(p) if w) for x in range(n))


def second(f,size):
    return sum(x*x for x in f)/size


def entropy(f,size):
    return tuple(sum(x*logs(x)[i] for x in f if x)/size for i in (0,1))


def channel_tests():
    rng = Random(6653)
    c = 0
    for n in (3,5,7,9,11):
        for _ in range(14):
            size = rng.randrange(1,n+1)
            f = [F(0)]*n
            for _ in range(size):
                f[rng.randrange(n)] += F(1)
            assert sum(f) == size
            pi, rho = [normalize([rng.randint(1,6) for _ in f]) for i in range(2)]
            s, t = conv(f,rho),conv(f,pi)
            v = conv(t,rho)
            assert v == conv(s,pi)
            q1 = second(f,size)-second(s,size)
            q2 = second(t,size)-second(v,size)
            assert q1 >= q2 >= 0
            if q1 == 0:
                continue
            d1 = entropy(f,size)[0]-entropy(s,size)[1]
            d2 = entropy(t,size)[1]-entropy(v,size)[0]
            assert d1 >= d2 and d1 >= q2/(2*max(t))
            c += 1
    return c


def family_tests():
    # Subgroups p^i Z of Z/p^k Z with two or three levels.
    rng = Random(22365)
    cases,steps = 0,0
    for p,k in ((3,3),(5,2),(7,2)):
        n = p**k
        N = range(n)
        groups = [{x for x in N if x % p**i == 0} for i in range(k+1)]
        for trial in range(4):
            size = 1 if trial == 0 else 3*trial+1
            f = [F(0)]*n
            for _ in range(size):
                f[rng.randrange(n)] += F(1)
            data = {}
            for i in range(1,k+1):
                pi = normalize([int(x in groups[i]) for x in N])
                raw = [rng.randrange(1,7)*(x in groups[i-1]) for x in N]
                rho = normalize(raw)
                h = conv(f,pi)
                g = conv(h,rho)
                a,c,M = second(h,size),second(g,size),max(h)
                assert a >= c > 0
                if a == c:
                    continue
                assert all(all(h[(x-y)%n] == h[x] for x in N) for y in groups[i])
                d = max(a-c, a*(logs(a/(2*c))[0]-1))/(2*M)
                data[i] = pi,rho,a,c,M,d
            for mask in range(1,2**k):
                S = [i for i in reversed(range(1,k+1)) if mask>>(i-1)&1]
                if any(i not in data for i in S):
                    continue
                sig = normalize([rng.randrange(1,7)*(x in groups[max(S)]) for x in N])
                g0 = conv(f,sig)
                g = g0
                dQ,dH = F(0),F(0)
                for i in S:
                    pi,rho,a,c,M,d = data[i]
                    assert all(x in groups[i] for x in N if sig[x])
                    before = conv(g,pi)
                    after = conv(before,rho)
                    assert second(before,size) >= a
                    assert second(after,size) <= c
                    nextg = conv(g,rho)
                    assert second(g,size)-second(nextg,size) >= a-c
                    assert entropy(g,size)[0]-entropy(nextg,size)[1] >= d
                    g = nextg
                    sig = conv(sig,rho)
                    assert g == conv(f,sig)
                    dQ += a-c
                    dH += d
                    steps += 1
                ratio = F(sum(bool(x) for x in g),size)
                assert second(g0,size) >= 1/ratio+dQ
                assert entropy(g0,size)[0]-entropy(g,size)[1] >= dH
                assert logs(max(g0))[0] >= -logs(ratio)[1]+dH
                cases += 1
    return cases,steps


def collisions():
    rng = Random(57254)
    words = cases = zeroes = 0
    for n in (3,5,7):
        N = range(n)
        for j in range(4):
            f = [F(int(rng.randrange(3)==0)) for x in N]
            f[0] = F(1)
            size = sum(f)
            V = list(range(j%n,n))
            Z = [[sum(f[(x-y)%n]*f[(x-z)%n] for x in N)/size for z in N] for y in N]
            rho = normalize([rng.randint(1,5) for _ in N])
            for q in (1,2,3):
                B = sum(Z[y][z]**q for y in V for z in V)/len(V)**2
                R = sum(rho[y]*rho[z]*Z[y][z]**q for y in N for z in N)
                tot = val = F(0)
                for x in product(N,repeat=q):
                    mask = [F(int(y in V and all(f[(i-y)%n] for i in x))) for y in N]
                    if not sum(mask):
                        zeroes += 1
                        continue
                    weight = (sum(mask)/len(V))**2
                    r = conv(normalize(mask),rho)
                    val += weight*sum(v*v for v in r)
                    tot += weight
                    words += 1
                assert tot == B*size**q
                assert val/tot <= R/(B*len(V))
                cases += 1
    return cases,words,zeroes


def constants():
    assert logs(F(105,100))[0] - F(300001,10**8) - F(1,1000) > F(44,1000)
    assert logs(F(97,100))[0] > F(4,1000)-F(99,100)*F(4,100)
    assert F(7,12) < 1-F(1,5)
    assert F(2,1)+F(1,5)+F(7,12) < 10
    # 24 p^-6 + 2 p^-8 + 20 eps p^-8 < 26 p^-6, p >= 2.
    assert F(24)+(2+F(20,10**12))/4 <= 26


if __name__ == '__main__':
    constants()
    families,steps = family_tests()
    draws,words,zeroes = collisions()
    print(json.dumps(dict(status="passed",channel_comparisons=channel_tests(),
                          subfamilies=families,subfamily_steps=steps,
                          posterior_laws=draws,nonempty_words=words,empty_words=zeroes),indent=2))

