"""Finite tests for (U85)-(U92) in odd cyclic groups.

All convolution laws and clipping identities use exact rational arithmetic.
Entropy comparisons use natural logarithms and a floating point tolerance.
These examples need not be progression-free and cannot prove predictability.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import log, fsum
import json

stats = Counter()


def normalized(a):
    total = sum(a)
    assert total > 0
    return [F(x, total) for x in a]


def conv(p, q):
    n = len(p)
    return [sum(p[i]*q[(s-i) % n] for i in range(n)) for s in range(n)]


def entropy(p):
    return -fsum(float(x)*log(float(x)) for x in p if x)


def kl(p, q):
    return fsum(float(x)*log(float(x/y)) for x, y in zip(p, q) if x)


def triple(signal, Y):
    n = len(signal)
    G = range(n)
    q = conv(signal, normalized([int(y in Y) for y in G]))
    total = [F(0)]*n
    mixture = [F(0)]*n
    z = sum(x**3 for x in q)
    for h, k in product(G, repeat=2):
        T = [y for y in Y if (y-h) % n in Y and (y-k) % n in Y]
        X = [signal[i]*signal[(i+h) % n]*signal[(i+k) % n] for i in G]
        p = F(len(T), len(Y)**3)
        if not T or not sum(X):
            continue
        R = conv(normalized(X), normalized([int(y in T) for y in G]))
        for i in G:
            total[i] += F(sum(X[(i-y) % n] for y in T), len(Y)**3)
            mixture[i] += p*sum(X)*R[i]/z
        stats['active_triples'] += 1
    assert total == [x**3 for x in q]
    assert mixture == normalized(total)
    for level in set(q):
        bad = [i for i in G if q[i] <= level]
        assert sum(mixture[i] for i in bad)*z <= level*sum(x*x for x in q)
        stats['cubic_tail_tests'] += 1


def walk(n, b, f):
    # Start with a nonuniform pair law and resample a shift from two observations.
    G = range(n)
    W = (0, 1, n-1)
    prior = normalized([int(x in W) for x in G])
    Z = {(y+v) % n for v in W for y in G if b[y]}
    H = [F(0)]*n
    joint = [[F(0)]*n for i in G]
    cost = 0.0
    for i, j in product(G, repeat=2):
        weight = [prior[v]*b[(i-v) % n]*b[(j-v) % n] for v in G]
        if not sum(weight):
            continue
        post = normalized(weight)
        cost += float(sum(weight))*kl(post, prior)
        stats['posterior_laws'] += 1
        for u in W:
            joint[(i-u) % n][(j-u) % n] += sum(weight)*post[u]
            for v in W:
                H[(u-v) % n] += weight[v]*post[u]
    assert all(joint[i][j] == b[i]*b[j] for i, j in product(G, repeat=2))
    assert sum(H) == 1 and all(H[i] == H[-i] for i in G)
    assert cost <= 2*(log(len(Z))-entropy(b))+1e-10
    R = conv(f, b)
    S = f
    for m in range(1, 5):
        S = conv(S, H)
        Rm = conv(S, b)
        tv = sum(abs(x-y) for x, y in zip(R, Rm))/2
        assert float(tv)**2 <= m*(entropy(S)-entropy(f))/4+1e-10
        stats['walk_checks'] += 1
    return H


def cells(f, b, H):
    G = range(len(f))
    n = len(f)
    R = conv(f, b)
    # Transcript splits first by parity of A, then by B conditional on that parity.
    info = 0.0
    probs = []
    for i, j in product(range(2), repeat=2):
        a0 = [f[x] if x % 2 == i else 0 for x in G]
        b0 = [b[y] if int((y+i) % n >= n//2) == j else 0 for y in G]
        mass = sum(a0)*sum(b0)
        if not mass:
            continue
        probs.append(mass)
        a1, b1 = normalized(a0), normalized(b0)
        info += float(mass)*(kl(a1, f)+kl(b1, b))
        r = conv(a1, b1)
        assert all(mass*x <= y for x, y in zip(r, R))
        levels = sorted(set(R)-{F(0)})
        rh = conv(r, H)
        tv = sum(abs(r[i]-rh[i]) for i in G)/2
        for lo, hi in product(levels, repeat=2):
            if lo > hi:
                continue
            r0 = [r[i] if R[i] <= hi else 0 for i in G]
            rh0 = conv(r0, H)
            band = sum(r[i] for i in G if lo <= R[i] <= hi)
            for missed in G:
                D = [i for i in G if R[i] >= lo and i != missed]
                assert sum(rh0[i] for i in D) >= band-r[missed]-tv
                assert sum(x*x for x in r0)*len(D)*lo*mass <= hi
                stats['clipped_interval_tests'] += 1
        stats['conditional_products'] += 1
    assert sum(probs) == 1 and abs(info-entropy(probs)) < 1e-10
    stats['entropy_splittings'] += 1


def main():
    for n in (5, 7, 9):
        for seed in (1, 2, 3, 4):
            signal = [((j+seed)**2+3*seed*j) % 11 for j in range(n)]
            Y = [j for j in range(n) if (j+seed) % 3]
            triple(signal, Y)
            f = normalized(signal)
            b = normalized([(i+1)*(1+(i*seed) % 4) if i in Y else 0 for i in range(n)])
            cells(f, b, walk(n, b, f))
    print(json.dumps(stats, sort_keys=True))


if __name__ == '__main__':
    main()
