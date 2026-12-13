"""Finite checks for (H33)-(H44). No asymptotic inference from these cases."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
import json
from math import comb, factorial, log, prod, sqrt


def conv(a, b):
    m = len(a)
    return tuple(sum(a[x] * b[(z-x) % m] for x in range(m)) for z in range(m))


def uniform(G, A):
    return tuple(Q(int(x in A), len(A)) for x in G)


def tv(p, q):
    return sum(abs(p[x] - q[x]) for x in p) / 2


def mixture(G, U, noise, l):
    return {s: sum(prod(noise[(x-y) % len(G)] for x in s) for y in U) / len(U)
            for s in product(G, repeat=l)}


def erasures(m, A, V, h, n, counts):
    G = range(m)
    U = [x for x in V if (x-h) % m in V]
    X = [x for x in A if (x+h) % m in A]
    assert U and X
    D = uniform(G, (0, 1, m-1))
    p = uniform(G, X)
    f = conv(p, D)
    F = conv(conv(tuple(int(x in A) for x in G), D), D)
    H = conv(D, D)
    q = mixture(G, U, p, n)
    assert sum(q.values()) == 1
    # Match the common part of each single-coordinate fibre.
    q0 = q
    charge = Q(0)
    for i in range(n):
        new = {}
        for s in q:
            new[s] = sum(H[(s[i]-t) % m]*q[s[:i]+(t,)+s[i+1:]] for t in G)
        assert sum(new.values()) == 1
        cost = Q(0)
        for rest in product(G, repeat=n-1):
            fibre = [rest[:i]+(t,)+rest[i:] for t in G]
            assert sum(q[s]-new[s] for s in fibre) == 0
            a = [max(q[s]-new[s], 0) for s in fibre]
            b = [max(new[s]-q[s], 0) for s in fibre]
            assert sum(a) == sum(b) and not any(x*y for x, y in zip(a, b))
            cost += sum(a)
            counts['matched_fibres'] += 1
        assert cost == tv(q, new)
        if i == 0:
            first = cost
        assert cost <= first
        charge += cost
        q = new
    assert q == mixture(G, U, conv(f, D), n)
    assert tv(q0, q) <= charge <= n*first
    for l in range(2, n):
        first_stage = mixture(G, U, f, l)
        second_stage = mixture(G, U, conv(f, D), l)
        corr = [sum(f[x]*f[(x+t) % m] for x in G) for t in G]
        assert m**l*sum(c*c for c in first_stage.values()) == sum(
            (m*corr[(x-y) % m])**l for x, y in product(U, repeat=2))/len(U)**2
        counts['mixture_squares'] += 1
        survival = {s: Q(sum(all((x-y) % m in A for x in s) for y in V), len(V))
                    for s in second_stage}
        R = [sum(p[x]*F[(x+t) % m] for x in G) for t in G]
        assert sum(survival[s]*v for s, v in second_stage.items()) == sum(
            R[(y-z) % m]**l for y, z in product(U, V))/(len(U)*len(V))
        counts['survival_moments'] += 1
        for threshold in sorted(set(survival.values())):
            def good_count(s):
                return sum(survival[t] >= threshold for t in combinations(s, l))
            all_old = sum(v for s, v in q0.items() if good_count(s) == comb(n, l))
            any_new = sum(v for s, v in q.items() if good_count(s))
            first_new = sum(v for s, v in second_stage.items() if survival[s] >= threshold)
            assert all_old-charge/(n-l+1) <= any_new <= comb(n, l)*first_new
            counts['deletion_bounds'] += 1


def entropy(p):
    return -sum(float(x)*log(x) for x in p if x)


def relative(m, counts):
    G = range(m)
    for ell in (1, 2, 3):
        for B in ((0, 2), (1, 2, 3)):
            b = uniform(G, B)
            sigma = uniform(G, (0, 1, 3))
            H = [Q(0)]*m
            for obs in product(G, repeat=ell):
                r = [sigma[v]*prod(b[(x-v) % m] for x in obs) for v in G]
                mass = sum(r)
                if mass:
                    for v, u in product(G, repeat=2):
                        H[(u-v) % m] += r[v]*r[u]/mass
            assert sum(H) == 1
            for A in ((1,), (0, 2), (0, 1, 2), G):
                p = uniform(G, A)
                ph = conv(p, H)
                phh = conv(ph, H)
                assert entropy(phh)-entropy(ph) <= entropy(ph)-entropy(p)+1e-12
                for r, u in ((p, ph), (ph, phh)):
                    a, c = conv(r, b), conv(u, b)
                    for test in product((0, Q(1, 2), 1), repeat=m):
                        a0 = sum(x*t for x, t in zip(a, test))
                        a1 = sum(x*t for x, t in zip(c, test))
                        # Only this entropy check uses a floating point tolerance.
                        assert ell*(sqrt(a0)-sqrt(a1))**2 <= entropy(u)-entropy(r)+1e-12
                        counts['relative_tests'] += 1


def parameters(counts):
    for m in range(2, 23):
        nodes = [1]+[10**5*j**4 for j in range(1, m+1)]
        c = [prod(Q(t, t-u) for t in nodes if t != u) for u in nodes]
        assert sum(c) == 1 and sum(map(abs, c)) < Q(1001, 1000)
        for i in range(1, m+1):
            assert sum(z*u**i for z, u in zip(c, nodes)) == 0
            counts['interpolation_moments'] += 1
        assert Q(20, 10**9*(100*m)**3)**(m+1)*prod(nodes)/factorial(m+1) < Q(1, 40)**m
    for a in (100, 1000, 10000):
        # alpha=1/a. Use integer n=100ab, and bound choose(n,b) by (3n/b)^b.
        for b in (1, 2, 5, 12):
            # (1+1/(2a))^(2a) < 3 by the exponential series.
            assert Q(1, a)**(50*b)*3**(50*b)*(300*a)**b < Q(1, 100)
            counts['exponential_bounds'] += 1


def distinct_addresses(counts):
    # (H43)-(H44) on small alphabets. Enumerate the hidden vector
    # and all proposed address offsets. Obs=(labels, addresses, contents)
    # with distinct addresses 0,...,ell-1, and all contents zero.
    # For one constraint per hidden entry the observed value only
    # translates the excluded symbol, so zero entails no loss.
    for q, size, P in ((2, 3, 3), (3, 2, 4), (4, 3, 3), (3, 4, 3)):
        c=Q(size-1,size)
        for ell in range(1,P+1):
            for labels in product(range(q), repeat=ell):
                weights=[]
                for a in range(q):
                    tot=0
                    for offset in range(P):
                        good=sum(all(lab==a or z[(i-offset)%P] != 0
                                     for i,lab in enumerate(labels))
                                 for z in product(range(size),repeat=P))
                        assert Q(good,size**P)==c**(ell-labels.count(a))
                        tot+=good
                        counts['posterior_likelihoods']+=1
                    weights.append(tot)
                pi=[Q(x,sum(weights)) for x in weights]
                for a in range(q):
                    assert pi[a]<=c**(-labels.count(a))/q
                    assert sum(pi[t]*pi[(t+a)%q] for t in range(q))<=sum(x*x for x in pi)
                counts['label_posteriors']+=1


def main():
    counts = Counter()
    for h in (0, 1, 2):
        erasures(5, {0, 1, 3}, {0, 1, 2, 4}, h, 4, counts)
        erasures(7, {0, 1, 3, 5}, {1, 2, 4, 5}, h, 3, counts)
    for m in (4, 5):
        relative(m, counts)
    parameters(counts)
    distinct_addresses(counts)
    print(json.dumps(dict(counts), sort_keys=True))


if __name__ == '__main__':
    main()
