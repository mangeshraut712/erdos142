"""Exact finite checks for information in two future sums.

Use standard Python with assertions enabled. Entropies are rational linear
combinations of logarithms of primes. No floating point logarithms occur.
These tests check finite identities and inequalities, without determining
the asymptotic constants.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import lcm, prod
import json

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


@lru_cache(None)
def factors(n):
    assert n > 0
    f = Counter()
    p = 2
    while p*p <= n:
        while n % p == 0:
            f[p] += 1
            n //= p
        p += 1
    if n > 1:
        f[n] += 1
    return f


def logs(terms):
    """Represent sum w log(x) by the coefficients of log(prime)."""
    out = Counter()
    for w, x in terms:
        assert x > 0
        for n, sign in ((x.numerator, 1), (x.denominator, -1)):
            for p, e in factors(n).items():
                out[p] += sign*w*e
    return {p: v for p, v in out.items() if v}


def nonnegative(terms):
    a = logs(terms)
    den = lcm(*(x.denominator for x in a.values()))
    return prod(Q(p)**int(w*den) for p, w in a.items()) >= 1


def energy(mu, nu, Z, q):
    return sum(w*v*Z[(x-y) % len(Z)]**q
               for x, w in mu.items() for y, v in nu.items())


def uniform(S):
    return {x: Q(1, len(S)) for x in S}


def model(m, W, Y, F, stats):
    """Observe y+t repeatedly with t uniform on W and fresh y uniform on Y."""
    assert len(F) == m and min(F) >= 0 and sum(F) > 0
    Z = tuple(Q(m*sum(F[i]*F[(i+h) % m] for i in range(m)), sum(F)**2)
              for h in range(m))
    b = Q(11, 10)
    n = len(Y)
    true_good = Q(sum(Z[(x-y) % m] >= b for x, y in product(Y, repeat=2)), n*n)

    @lru_cache(None)
    def maximum(k):
        return max(energy(uniform(A), uniform(A), Z, 1)
                   for A in combinations(range(m), k))

    @lru_cache(None)
    def law(T):
        count = Counter((t+y) % m for t in T for y in Y)
        mu = {x: Q(c, n*len(T)) for x, c in count.items()}
        assert max(mu.values()) <= Q(1, n)
        h = tuple((w, 1/(n*w)) for w in mu.values())  # entropy minus log |Y|
        return mu, h

    def conditioned(T, h):
        # Condition on a tuple event of probability at least 1/2. For each
        # observed sum tuple the posterior remains uniform on valid shifts.
        ell = 3
        paths = defaultdict(list)
        tuples = list(product(Y, repeat=ell))
        good = {ys for ys in tuples if ys[0] != Y[0]}
        alpha = Q(len(good), n**ell)
        assert Q(1, 2) <= alpha < 1
        for t in T:
            for ys in tuples:
                paths[tuple((t+y) % m for y in ys)].append(t)
        costs = []
        raw = []
        for c, U in paths.items():
            raw.append((Q(len(U), len(T)*n**ell), Q(len(T), len(U))))
            P = [t for t in U if tuple((x-t) % m for x in c) in good]
            if P:
                costs.append((Q(len(P), len(T)*len(good)), Q(len(T), len(P))))
                stats["reduced_posteriors"] += int(len(P) < len(U))
        assert sum(w for w, x in costs) == 1
        assert nonnegative([(ell*w, x) for w, x in h] +
                           [(-w, x) for w, x in raw])
        assert nonnegative(raw + [(1, 2)] + [(-alpha*w, x) for w, x in costs])
        stats["conditioned_tuple_tests"] += 1

    @lru_cache(None)
    def step(T):
        mu, h = law(T)
        posterior = {x: tuple(t for t in T if (x-t) % m in Y) for x in mu}
        J = Counter(((t+y) % m, (t+z) % m)
                    for t in T for y, z in product(Y, repeat=2))
        J = {k: Q(v, len(T)*n*n) for k, v in J.items()}
        assert sum(J.values()) == 1
        assert sum(w for (x, y), w in J.items() if Z[(x-y) % m] >= b) == true_good
        conditioned(T, h)
        drop = list(h)
        gain = []
        for x, P in posterior.items():
            mu1, h1 = law(P)
            assert mu[x] == Q(len(P), n*len(T))
            for y in mu:
                assert J.get((x, y), 0) == mu[x]*mu1.get(y, 0)
            drop.extend((-mu[x]*w, r) for w, r in h1)
            gain.append((mu[x], Q(len(T), len(P))))
        info = [(w, w/(mu[x]*mu[y])) for (x, y), w in J.items()]
        assert logs(gain) == logs(h)
        assert logs(drop) == logs(info)
        assert nonnegative(info)
        stats["predictive_states"] += 1
        stats["positive_information"] += int(bool(logs(info)))

        # Dyadic lower endpoints for z = log_2(1/(|Y| mu(x))).
        lower = {x: 0 for x in mu}
        bins = {}
        a = 1
        while any(n*w*2**a <= 1 for w in mu.values()):
            bins[a] = {x: w for x, w in mu.items() if n*w*2**a <= 1}
            for x in bins[a]:
                lower[x] = a
            a *= 2
        for x, w in mu.items():
            lo = lower[x]
            assert 1 >= n*w*2**lo and n*w*2**max(1, 2*lo) > 1
        for i, A in bins.items():
            mass = sum(A.values())
            cap = max(A.values())/mass
            k = int(1/cap)
            norm = {x: w/mass for x, w in A.items()}
            assert cap <= 1/(mass*n*2**i)
            assert energy(norm, norm, Z, 1) <= maximum(k)
            stats["capped_laws"] += 1
            stats["nonuniform_capped_laws"] += int(len(set(norm.values())) > 1)
            for j, B in bins.items():
                success = sum(w*v for x, w in A.items() for y, v in B.items()
                              if Z[(x-y) % m] >= b)
                for q in (1, 2, 3, min(i, j)+1):
                    cross = energy(A, B, Z, q)
                    assert b**q*success <= cross
                    assert cross**2 <= energy(A, A, Z, q)*energy(B, B, Z, q)
                    stats["mixed_moment_bounds"] += 1
                    stats["unequal_dyadic_bounds"] += int(i != j and success > 0)
        moment = sum(w*lower[x]*lower[y] for (x, y), w in J.items())
        by_shift = sum(sum(lower[(t+y) % m] for y in Y)**2
                       for t in T)*Q(1, len(T)*n*n)
        average = sum(mu[x]*lower[x] for x in mu)
        assert moment == by_shift >= average**2
        stats["strict_conditional_jensen"] += int(moment > average**2)
        # Variational inequality for the product test on good differences.
        test = {(x, y): lower[x]*lower[y]*int(Z[(x-y) % m] >= b)
                for x, y in product(mu, repeat=2)}
        mgf = sum(mu[x]*mu[y]*2**d for (x, y), d in test.items())
        signal = sum(w*test[k] for k, w in J.items())
        assert nonnegative(info + [(1, mgf), (-signal, 2)])
        stats["positive_product_tests"] += int(signal > 0)
        return info

    # Direct enumeration of all ordered histories, retaining multiplicity.
    cumulative = []
    previous = None
    for r in range(4):
        paths = defaultdict(list)
        for t in W:
            for ys in product(Y, repeat=r):
                paths[tuple((t+y) % m for y in ys)].append(t)
        K, H, I = [], [], []
        for observed, candidates in paths.items():
            T = tuple(candidates)
            assert T == tuple(t for t in W if all((x-t) % m in Y for x in observed))
            w = Q(len(T), len(W)*n**r)
            _, h = law(T)
            info = step(T)
            H.extend((w*c, x) for c, x in h)
            I.extend((w*c, x) for c, x in info)
            K.append((w, Q(len(W), len(T))))
            stats["ordered_histories"] += 1
        assert logs(cumulative) == logs(K)
        if previous is not None:
            assert logs(previous) == logs(H)
        previous = H + [(-w, x) for w, x in I]
        cumulative.extend(H)
        stats["entropy_chain_levels"] += 1


def main():
    stats = Counter()
    model(11, (0, 1, 2, 4, 7), (0, 1, 3), (3, 2, 1, 2)+(0,)*7, stats)
    model(13, (0, 1, 2, 4, 6, 8, 10, 12), (0, 1, 2), (2, 1, 3)+(0,)*10, stats)
    model(7, (0, 1, 4), (0, 1), (1,)*7, stats)
    for key in ("positive_information", "unequal_dyadic_bounds",
                "nonuniform_capped_laws", "positive_product_tests",
                "strict_conditional_jensen", "reduced_posteriors"):
        assert stats[key] > 0
    print(json.dumps(stats, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
