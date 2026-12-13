"""Exact tests of U49, the U50 margins and the conditional costs in U47--U51."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
import json
from math import prod


def selection(m, width, h, stats):
    # f is zero outside [-1,1], with a maximum equal to h times its
    # relative mean on the three sites. The column trials use cap h*d.
    V = list(range(-width, width+1))
    domain = range(-1-width, 2+width)
    g = [F(0)]*m
    g[-1], g[0], g[1] = F(1, 5), F(h, 5), F(2-h, 5)
    beta, d = F(3, m), F(1, 5)
    assert max(g) <= d*h and sum(g) == m*d*beta
    c = F(3, len(domain))
    Z = [sum(g[x]*g[(x+j) % m] for x in range(m))/(m*beta*d*d) for j in range(m)]
    K = Counter((x-y) % m for x, y in product(V, repeat=2))
    rows = Counter()
    for s in domain:
        ps = [g[(s+y) % m]/(d*h) for y in V]
        for mask in range(1 << len(V)):
            rows[mask] += prod(p if (mask >> i) & 1 else 1-p
                               for i, p in enumerate(ps))/len(domain)
    assert sum(rows.values()) == 1
    law = {(1 << len(V))-1: F(1)}
    for q in range(1, 5):
        next_law = Counter()
        for u, r in law.items():
            for v, t in rows.items():
                next_law[u & v] += r*t
        law = next_law
        assert sum(law.values()) == 1
        # Count ordered pairs directly from the full law of selected sets.
        pairs = Counter()
        for mask, prob in law.items():
            Y = [v for i, v in enumerate(V) if (mask >> i) & 1]
            for y, yp in product(Y, repeat=2):
                pairs[(y-yp) % m] += prob/(len(V)**2)
        M = sum(F(K[j], len(V)**2)*Z[j]**q for j in K)
        A = (c/h**2)**q*M
        D = c**q*(h**(-q)-Z[0]**q/h**(2*q))/len(V)
        assert D >= 0 and A+D == sum(pairs.values()) and A > 0
        assert D/A <= h**q/(len(V)*M)
        for j in range(m):
            nu = F(K[j], len(V)**2)*Z[j]**q/M
            assert pairs[j] == A*nu+(D if j == 0 else 0)
            stats['weighted_difference_fibers'] += 1
        stats['bernoulli_examples'] += 1
        stats['positive_diagonal_corrections'] += int(D > 0)


def pair_contraction(stats):
    # Compute every autocorrelation directly. Compare squared values
    # under difference laws even when pointwise domination fails.
    for m in (5, 7):
        for a in product(range(2), repeat=m):
            if not any(a):
                continue
            for J in ((0, 1, -1), (0, 2, -2)):
                first = [sum(a[(x-j) % m] for j in J) for x in range(m)]
                f = [sum(first[(x-j) % m] for j in J) for x in range(m)]
                Z = [len(J)**4*sum(a[x]*a[(x+h) % m] for x in range(m)) for h in range(m)]
                U = [sum(f[x]*f[(x+h) % m] for x in range(m)) for h in range(m)]
                if any(u > z for u, z in zip(U, Z)):
                    stats["pointwise_failures"] += 1
                for mask in range(1, 1 << m):
                    ys = [x for x in range(m) if mask & (1 << x)]
                    assert sum(Z[x-y]**2-U[x-y]**2 for x, y in product(ys, repeat=2)) >= 0
                    stats['squared_pair_contractions'] += 1
    assert stats['pointwise_failures'] > 0


def margins(stats):
    eta = F(1, 10**6)
    # Rational lower bound on (sqrt(1-eta)-sqrt(18eta))^2.
    e = F(4243, 10**6)
    assert e*e >= 18*eta
    retained = (1-eta-e)**2
    assert retained*F(106, 100) > F(105, 100)
    assert retained*F(103, 100)*F(999, 1000) >= F(101, 100)
    assert F(997, 1000)*F(103, 100)*F(999, 1000) >= F(102, 100)
    assert (1-eta)**2*(1-3*eta) >= 1-5*eta
    assert 1-F(1, 8)-F(1, 2)-eta**2 > F(1, 5)
    assert 1-(16+2*(12+5))*eta*53**2 > F(85, 100)
    assert F(85, 500)-(1+eta)/20 > F(1, 10)
    for i in range(1000):
        sigma = 1+F(i, 3000)
        w = (12-5*sigma)/8
        v = (4+sigma)/8
        H = sigma+w
        W = (20+5*sigma)/8
        assert w < sigma and H < 2 and 2*H < 4
        assert 4-w == 2*H-v == H+2*v == W
        assert F(1, 8)+1+H < W
        assert 1/(2+W) == 8/(36+5*sigma) > F(3, 16)
        assert F(7, 8)/(2+W) == 7/(36+5*sigma)
        stats['rank_exponents'] += 1
    assert -F(1, 8) == 2*F(1, 8)-F(3, 8) == F(1, 8)+2*F(3, 8)-1
    # Iterate heights at L = 2^j. Compare exponents so L can be enormous.
    for j in range(2, 1025):
        exp = j
        i = 0
        while 2*exp > j:
            after = 2*exp-j-1
            assert 2*(j+exp) == 3*j+after+1
            exp = after
            i += 1
            assert exp == j+1-2**i and exp > -1
            stats['height_steps'] += 1
        assert 2*(exp+j) <= 3*j and i <= j.bit_length()+1


if __name__ == "__main__":
    stats = Counter()
    for width in (1, 2):
        for m in (9, 11, 13):
            for h in (F(1), F(4, 3), F(7, 4), F(2)):
                selection(m, width, h, stats)
    pair_contraction(stats)
    margins(stats)
    print(json.dumps(stats, sort_keys=True))
