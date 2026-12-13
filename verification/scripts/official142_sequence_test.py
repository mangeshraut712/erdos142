"""Exact finite checks of the likelihood identities in H47--H57.

The examples test normalization, conditioning and finite moment bounds.
They do not presume the asymptotic hypotheses of the density increment.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
import json
from math import isqrt, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

TAU = Q(1, 10**4)


def average(values):
    values = tuple(values)
    return Q(sum(values), len(values))


def smooth(f, shifts):
    m = len(f)
    return tuple(average(f[(x-a) % m] for a in shifts) for x in range(m))


def grouping(f, V, Vplus, r, stats):
    """H47. Group weighted draws before convolving with the function."""
    G = range(len(f))
    m = len(G)
    pattern = (10, 11, 10) if r == 2 else (1, 2, 5, 3, 7)
    weights = {y: pattern[i % len(pattern)] for i, y in enumerate(sorted(V))}
    total = sum(weights.values())
    nu = {y: Q(w, total) for y, w in weights.items()}
    groups = defaultdict(Counter)
    for draw in product(V, repeat=r):
        a = tuple((draw[0]-y) % m for y in draw)
        groups[a][draw[0]] += prod(nu[y] for y in draw)
    rebuilt = [Q(0)]*m
    q = [sum(nu[y]*f[(x-y) % m] for y in V) for x in G]
    vertex_sum = mass = integral = bad = Q(0)
    # The bound on exceptional weight uses exp(b_0) and exp(3u).
    cap, slack = len(V)*max(nu.values()), Q(5, 4)
    for tail in product(G, repeat=r-1):
        a = (0,)+tail
        Z = {y for y in Vplus if all((y-t) % m in Vplus for t in a)}
        vertex_sum += len(Z)
        if a not in groups:
            continue
        joint = groups[a]
        pi = sum(joint.values())
        post = {y: v/pi for y, v in joint.items()}
        assert sum(post.values()) == 1 and set(post) <= Z
        assert pi*max(post.values()) <= max(nu.values())**r
        if max(post.values())*len(Z) > (cap*slack)**r:
            bad += pi
            stats["exceptional_groups"] += 1
        X = [prod(f[(x+t) % m] for t in a) for x in G]
        chi = average(X)
        assert chi <= average(f)*max(f)**(r-1)
        integral += pi*chi
        mass += pi
        for x in G:
            rebuilt[x] += pi*sum(w*X[(x-y) % m] for y, w in post.items())
        stats["positive_difference_groups"] += 1
    assert mass == 1 and vertex_sum == len(Vplus)**r
    assert bad <= (Q(len(Vplus), len(V))/slack)**r
    assert rebuilt == [z**r for z in q] and average(rebuilt) == integral
    stats["weighted_powers"] += 1


def scores(f, V, d, n, S, stats):
    """H49. Compute products directly and by all successive row ratios."""
    G = range(len(f))
    m = len(G)
    factors = [tuple(TAU+f[(x-y) % m]/d for y in V) for x in G]
    table = {(): Q(1)}
    for j in range(n):
        for s in product(G, repeat=j):
            prefix = [prod((factors[x][i] for x in s), start=Q(1))
                      for i in range(len(V))]
            post = [u/sum(prefix) for u in prefix]
            assert max(post)*len(V) <= (1+max(f)/(d*TAU))**j
            for z in G:
                ratio = TAU+sum(w*f[(z-y) % m] for y, w in zip(V, post))/d
                row = s+(z,)
                value = average(prod(factors[x][i] for x in row)
                                for i in range(len(V)))
                assert value == table[s]*ratio
                table[row] = value
                stats["score_ratios"] += 1
    # Use the exact maximum conditional moment in place of H46.
    for domain in (S, G):
        for p in (2, 3):
            bound = Q(1)
            for j in range(n):
                bound *= max(average((table[s+(x,)]/table[s])**p for x in domain)
                             for s in product(domain, repeat=j))
                assert average(table[s]**p for s in product(domain, repeat=j+1)) <= bound
                stats["iterated_moments"] += 1
    return {s: v for s, v in table.items() if len(s) == n}


def shift_scores(table, D, m, n):
    # Apply the independent shifts directly on the full product table.
    for i in range(n):
        table = {s: average(table[s[:i]+((s[i]+a) % m,)+s[i+1:]] for a in D)
                 for s in table}
    return table


def model(m, host, A, V, Vplus, D, n, stats):
    G = range(m)
    assert A <= host and V <= Vplus and {(-a) % m for a in D} == D
    S = {(x+y) % m for x in host for y in V}
    beta, beta_plus, d = Q(len(host), m), Q(len(S), m), Q(len(A), len(host))
    phi = tuple(int(x in A) for x in G)
    first = smooth(phi, D)
    twice = smooth(first, D)
    for f in (phi, twice):
        for r in (2, 3, 4):
            grouping(f, V, Vplus, r, stats)
    raw, once, final = [scores(f, sorted(V), d, n, S, stats)
                        for f in (phi, first, twice)]
    # H52. Check the one-coordinate identity with the opposite sign
    # convention, then compute the conditional mean for every tuple.
    for x, y in product(G, V):
        shifted = average(phi[(x+a+b-y) % m] for a, b in product(D, repeat=2))
        assert shifted == twice[(x-y) % m]
        stats["single_row_shifts"] += 1
    assert shift_scores(raw, D, m, n) == once
    assert shift_scores(once, D, m, n) == final
    stats["conditional_tensor_means"] += 2*len(raw)
    assert any(average(raw[tuple((x+a) % m for x in s)] for a in D) != once[s]
               for s in raw)

    unit = d*d*beta
    moment = sum(Q(sum((y-h) % m in V for y in V), len(V)**2) *
                 (Q(sum((x+h) % m in A for x in A), m)/unit)**n for h in G)
    candidates = [{y for y in V if (x-y) % m in A} for x in G]
    for s, score in raw.items():
        for omit in range(n):
            keep = s[:omit]+s[omit+1:]
            survivors = V.intersection(*(candidates[x] for x in keep))
            lower = TAU*Q(len(survivors), len(V))/d**(n-1)
            assert score >= lower
            stats["one_row_deletions"] += 1
            if survivors and survivors.isdisjoint(candidates[s[omit]]):
                stats["rescued_by_floor"] += 1
            if (lower/TAU)**3 >= moment:
                assert (score/TAU)**3 >= moment
                stats["good_subsequences"] += 1

    # H50. Direct latent path counts give the normalized row measure.
    # Remove the common normalizer before taking the 3/2 power.
    counts = Counter()
    for y, z in product(V, repeat=2):
        options = [x for x in S if {y, z} <= candidates[x]]
        counts.update(product(options, repeat=n))
    total = sum(counts.values())
    assert total == len(V)**2*(m*unit)**n*moment
    scale = (beta_plus/beta)**n/moment
    cutoff = 2
    cubed = Q(0)
    path_cubes = 0
    step_cap = Q(0)
    for s in product(S, repeat=n):
        Y = V
        ratios = Q(1)
        for x in s:
            if len(Y) < cutoff:
                break
            step_cap = max(step_cap, average((Q(len(Y & candidates[t]), len(Y))/d)**3
                                             for t in S))
            ratios *= Q(len(Y & candidates[x]), len(Y))/d
            Y = Y & candidates[x]
        if len(Y) < cutoff:
            stats["tilted_cutoff_exclusions"] += 1
            continue
        root = Q(len(Y), len(V))/d**n
        R = Q(counts[s]*len(S)**n, total)
        assert ratios == root and R == scale*root**2
        cubed += ratios**3
        assert isqrt(counts[s])**2 == counts[s]
        path_cubes += isqrt(counts[s])**3
        stats["tilted_survivors"] += 1
    assert cubed == path_cubes/(len(V)*d**n)**3
    assert cubed <= (len(S)*step_cap)**n


def posterior(m, V, noise, n, stats):
    """H57. Condition a latent-path distribution on h and then on rows."""
    G = range(m)
    Vh = {h: [y for y in V if (y-h) % m in V] for h in G}
    Vh = {h: U for h, U in Vh.items() if U}
    domain = {(x+y) % m for x in noise for y in V}
    width = len(domain)
    total = sum(noise.values())
    # Give the differences a nonuniform law and generate full paths
    # from arbitrary integer noise weights, including zero-probability sites.
    paths = [Counter() for _ in range(n+1)]
    for h, U in Vh.items():
        for y in U:
            for xs in product(noise, repeat=n):
                weight = (h+1)*prod(noise[x] for x in xs)
                sequence = tuple((y+x) % m for x in xs)
                for j in range(n+1):
                    paths[j][h, sequence[:j], y] += weight
    for h, U in Vh.items():
        denominator = sum(paths[0][h, (), y] for y in U)
        assert denominator == (h+1)*len(U)*total**n
        for j, level in enumerate(paths):
            mass = Q(0)
            tails = Counter()
            for s in product(domain, repeat=j):
                vertices = [level[h, s, y] for y in U]
                prob = Q(sum(vertices), denominator)
                mass += prob
                relative = prob*width**j
                likelihoods = [prod((Q(width*noise.get((x-y) % m, 0), total)
                                     for x in s), start=Q(1)) for y in U]
                assert relative == average(likelihoods)
                if not prob:
                    stats["impossible_prefixes"] += 1
                    continue
                post = [Q(v, sum(vertices)) for v in vertices]
                divisor = len(U)*relative
                assert post == [w/divisor for w in likelihoods]
                bound = Q(width*max(noise.values()), total)**j/divisor
                assert max(post) == max(likelihoods)/divisor <= bound
                if j < n:
                    for x in domain:
                        next_count = sum(paths[j+1][h, s+(x,), y] for y in U)
                        prediction = sum(w*noise.get((x-y) % m, 0)
                                         for w, y in zip(post, U))/total
                        assert prediction == Q(next_count, sum(vertices))
                        stats["conditional_predictions"] += 1
                for cutoff in (Q(1, 4), Q(1, 2), Q(3, 4)):
                    if relative < cutoff:
                        tails[cutoff] += prob
                stats["conditional_posteriors"] += 1
                if max(post) < bound:
                    stats["strict_posterior_caps"] += 1
            assert mass == 1 and all(weight <= eps for eps, weight in tails.items())
            stats["nonempty_likelihood_tails"] += len(tails)


def main():
    stats = Counter()
    cases = [
        (5, set(range(5)), {0, 1, 3}, {0, 1, 2, 4}, set(range(5)), {0, 1, 4}, 4),
        (7, {0, 1, 2, 3}, {0, 2, 3}, {0, 1, 6}, {0, 1, 2, 5, 6}, {0, 2, 5}, 3),
        (9, {0, 1, 2, 3}, {1, 2}, {0, 1, 2}, set(range(6)), {0, 1, 8}, 3),
    ]
    for args in cases:
        model(*args, stats)
    laws = [
        (5, {0, 1, 3, 4}, {0: 1, 1: 3, 3: 5}, 4),
        (7, {0, 1, 6}, {0: 9, 1: 2, 6: 1}, 3),
        (5, {0, 1, 2}, {0: 1, 1: 2, 2: 3, 3: 4, 4: 5}, 3),
    ]
    for args in laws:
        posterior(*args, stats)
    for key in ("exceptional_groups", "rescued_by_floor", "good_subsequences", "tilted_survivors",
                "tilted_cutoff_exclusions", "impossible_prefixes",
                "strict_posterior_caps", "nonempty_likelihood_tails"):
        assert stats[key] > 0
    print(json.dumps({"status": "passed", "score_models": len(cases),
                      "posterior_models": len(laws), **stats}, sort_keys=True))


if __name__ == "__main__":
    main()
