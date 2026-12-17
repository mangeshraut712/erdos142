"""Finite checks for the loss inequalities and the fixed-composition example.

Use integers for the exponential of entropy differences and rational
enclosures from the positive series of atanh. No logarithm is approximated
by a floating-point operation.
"""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import comb, prod
import json


@lru_cache(None)
def logs(n):
    if n == 0:
        return Q(0), Q(0)
    l = n.bit_length() - 1
    if n == 2:
        l = 0
    z = Q(n - 2**l, n + 2**l)
    terms = 20
    lo = 2*sum((z**(2*i+1) / (2*i+1) for i in range(terms)), Q())
    hi = lo + 2*z**(2*terms+1)/((2*terms+1)*(1-z*z))
    if l:
        a, b = logs(2)
        lo += l*a
        hi += l*b
    return lo, hi


@lru_cache(None)
def mass(f):
    return sum(x*x for x in f), prod(x**x for x in f), sum(x*logs(x)[0] for x in f), sum(x*logs(x)[1] for x in f)


def conv(f, p):
    return tuple(sum(w*f[(x-j) % len(f)] for j, w in enumerate(p)) for x in range(len(f)))


def scale(f, x):
    return tuple(x*a for a in f)


def check():
    ncheck = strictq = stricth = mixed = 0
    for n in range(2, 6):
        rows = [v for v in product(range(2), repeat=n) if sum(v)]
        if n < 4:
            rows = [v for v in product(range(3), repeat=n) if sum(v)]
        for f, p, q in product(rows, repeat=3):
            fp, fq = conv(f, p), conv(f, q)
            x, y, b, c = (scale(f, sum(p)*sum(q)), scale(fp, sum(q)),
                           scale(fq, sum(p)), conv(fp, q))
            assert c == conv(fq, p)
            xx, hx, _, _ = mass(x)
            yy, hy, _, _ = mass(y)
            bb, hb, lb, _ = mass(b)
            cc, hc, _, uc = mass(c)
            assert xx - yy >= bb - cc >= 0
            assert hx*hc >= hy*hb and hb >= hc
            strictq += int(xx-yy > bb-cc)
            stricth += int(hx*hc > hy*hb)
            if bb == cc:
                assert hb == hc
            else:
                assert 2*max(b)*(lb-uc) >= bb-cc
                assert 2*max(b)*(lb-uc) >= bb*(logs(bb)[1]-logs(2*cc)[0]-1)
                mixed += 1
            ncheck += 1
    return dict(cyclic=ncheck, strict_sq=strictq, strict_entropy=stricth,
                positive_channel_loss=mixed)


def rare():
    # M is the reciprocal exceptional coordinate frequency in the layer,
    # each original coordinate has exceptional probability 1/M².
    checked = 0
    for M in range(2, 41):
        for j in (1, 2, M):
            n = M*j
            mass0 = Q(comb(n, j)*(M*M-1)**(n-j), (M*M)**n)
            a = M**2*Q(1,M*M) + Q(M*M-1, M*M)*Q(M, M+1)**2
            assert a == 1+Q(M-1,M+1)
            assert mass0 >= Q(1,M**j)*Q(M*M-1,M*M)**n
            assert mass0 <= Q(3,M)**j
            assert 1/mass0 >= 1+n*(a-1)
            # Every subfamily of length t has hypergeometric projections.
            for t in sorted({0,1,min(n,2),min(n,4),n//2,n-1,n}):
                esq = Q()
                maxdensity = Q()
                for k in range(max(0,t-(n-j)),min(t,j)+1):
                    prior = Q(comb(t,k)*(M*M-1)**(t-k), (M*M)**t)
                    actual = Q(comb(t,k)*comb(n-t,j-k), comb(n,j))
                    esq += actual*actual/prior
                    maxdensity = max(maxdensity,actual/prior)
                assert maxdensity >= esq >= 1+t*(a-1)
                checked += 1
    return checked


if __name__ == '__main__':
    print(json.dumps({**check(), 'layer_subfamilies':rare()}, indent=2, sort_keys=True))

