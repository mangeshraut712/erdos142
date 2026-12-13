"""Exact regressions for the December moment and shift review.

These test algebraic identities and boundary cases, not asymptotic existence.
Run with Python 3.10+ using the standard library.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial, prod


def require(statement):
    if not statement:
        raise AssertionError("moment review regression failed")


def falling(n, j):
    return prod(n - i for i in range(j))


def slice_cutoff():
    # The binary cube in F_3^3 has no nonconstant progression. On this
    # block compare the ordered-completion formula at k=4 with a genuine
    # size-five law, then set every higher moment to zero as in the papers.
    cube = tuple(product(range(2), repeat=3))
    for x, y in combinations(cube, 2):
        require(tuple((-a-b) % 3 for a, b in zip(x, y)) not in cube)
    n, k, m = len(cube), 4, 5
    configs = [set(t) for t in combinations(cube, m)]
    moments = {}
    for s in range(k + 2):
        for sites in combinations(cube, s):
            S = frozenset(sites)
            if s > k:
                moments[S] = Q(0)
                continue
            completions = falling(n-s, k-s)
            value = Q(falling(m, s) * completions, falling(n, k))
            require(value == Q(sum(S <= A for A in configs), comb(n, m)))
            moments[S] = value
    tests = boundary = 0
    for S, value in moments.items():
        if len(S) > k:
            continue
        residual = sum(moments[S | {x}] for x in cube) - m * value
        if len(S) < k:
            require(residual == 0)
            tests += 1
        else:
            require(residual == (k-m) * value < 0)
            boundary += 1
    # A null condition at order two must annihilate every singleton,
    # including points outside the block (where the variable is zero).
    for a in product(range(3), repeat=3):
        null = sum(moments.get(frozenset((a, x, y)), 0)
                   for x in cube for y in cube)
        null -= 2*m*sum(moments.get(frozenset((a, x)), 0) for x in cube)
        null += m*m*moments.get(frozenset((a,)), 0)
        require(null == 0)
    for d in range(2, 65):
        D, k = 2*d + 2, 2*d
        require(3*k*(k + 3*comb(k, 2)) <= 6*D**3)
        require(24*D**3 < (100*D)**(120*D))
    require(Q(3, 1) / Q(3, 4) == 4)
    return tests, boundary


def noncyclic_erasure():
    # In F_3^2 a site can have multiple witnesses and the two ordered
    # equations coincide up to sign. Check the weighted D,J,K expansion
    # on this noncyclic group with an inhomogeneous Bernoulli field.
    sites = tuple(product(range(3), repeat=2))
    probability = {x: Q(i+1, 64) for i, x in enumerate(sites)}

    def subsets(S):
        for j in range(len(S)+1):
            yield from map(frozenset, combinations(S, j))

    def completions(S):
        return [tuple((-a-b) % 3 for a, b in zip(x, y))
                for x, y in combinations(S, 2)]

    def weight(S):
        return prod(probability[x] for x in S)

    free = {S: set(completions(S)) for S in subsets(sites)
            if S.isdisjoint(completions(S))}
    require(any(len(C) < comb(len(S), 2) for S, C in free.items()))
    both = shared = 0
    for S, T in product(free, repeat=2):
        J0, K0 = free[S] & T, free[T] & S
        both += bool(J0 and K0)
        shared += bool((S & T) and (J0 or K0))
        W = sum(prod(1/probability[x]-1 for x in D) for D in subsets(S & T))
        signed = sum((-1)**(len(J)+len(K)) for J in subsets(J0)
                     for K in subsets(K0))
        require((S & T).isdisjoint(J0 | K0) and J0.isdisjoint(K0))
        expected = weight(S | T) if S | T in free else 0
        require(weight(S)*weight(T)*W*signed == expected)
    require(both > 0 and shared > 0)
    return len(free)**2, both, shared


def two_widths():
    # Exact one-frequency arcs at the boundary w_o = lambda*v/8.
    # The old cap substitution would demand w <= lambda_i*v/8.
    # Use floor radii, so the discrete support and regularity tests
    # exercise actual finite cyclic groups without materializing them.
    cases = 0
    eps = Q(1, 10**12)
    for cap in (10**6, 10**40, 10**400):
        outer = eps / (100*cap)
        inner = outer / 1000
        M = (16*outer.denominator)**5 + 1

        def radius(width):
            return (width*M)//1

        def size(width):
            return 2*radius(width)+1

        for v in (Q(1, 8), Q(1, 23)):
            wo = outer*v/8
            for ratio in (Q(1, 4), Q(3, 8), Q(1, 2)):
                w = (1-ratio*outer)*wo
                for width, lam in ((v, outer), (wo, outer), (w, inner)):
                    require(size((1+lam)*width)-size((1-lam)*width)
                            <= eps*size(width))
                require(w > inner*v/8)
                require(size((1+outer)*wo) <= 2*size(w))
                vp = radius((1+inner)*w)
                require(vp + radius(outer*wo/10) <= radius(wo))
                require(radius(v)+vp+2*radius(inner*w/8) <= radius((1+outer)*v))
                cases += 1
    return cases


def margins():
    # A jump can occur in the part of the width range below v/2. Here
    # R=1 and epsilon=10^-10 give lambda=10^-12, as at unit density.
    lam = Q(1, 10**12)
    v = Q(1, 8)
    M = 16*lam.denominator+1

    def size(width):
        return 1 + 2*((width*M)//1)

    lo, hi = (1-lam)*v/2, (1+lam)*v
    require(size(lo) < size(v/2))
    require(2*hi < 5*lo and size(hi) <= 5*size(lo))
    # The weaker range v <= 1 does not suffice with log 4 replaced by 4/3.
    for v in (Q(1), Q(1, 4), Q(1, 64), Q(1, 192), Q(1, 10**30)):
        gap = (1-v/64)*(1+4*v/15) - (1+v/4)
        require(gap == v*(1-4*v)/960)
        require((gap > 0) == (v < Q(1, 4)))
    # For L >= 10, exp(20L) >= (20L)^8/8!, u <= 10030 L^2.
    require(30*10030**2*factorial(8) < 20**8*10**4)
    require(Q(4, 5*300*10030**2) > Q(1, 10**11))


if __name__ == "__main__":
    print("Cardinality identities and next-degree failures", slice_cutoff())
    print("Noncyclic erasures, bidirectional and shared-site cases", noncyclic_erasure())
    print("Nested-width boundary cases", two_widths())
    margins()
    print("Signed moment and overlap constants passed")
