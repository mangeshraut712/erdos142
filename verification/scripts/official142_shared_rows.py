"""Finite tests for the shared-row proof H14--H31.

Enumerate latent paths and compare with the reweighted row calculation.
Conditional laws, path masses, variation distances and moment bounds are
exact rationals. Information and large parameter checks use logarithms.
Finite tests do not establish the asymptotic estimates.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
import json
from math import comb, fsum, log, log1p, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def normalized(w):
    total = sum(w)
    return [Q(x, total) for x in w]


def tv(p, q):
    return sum(abs(x-y) for x, y in zip(p, q))/2


def conv(f, p):
    m = len(f)
    return [sum(f[(i-j) % m]*w for j, w in enumerate(p) if w)
            for i in range(m)]


def runs(M, host, A, V, Vplus, n, r, stats):
    assert A <= host and V <= Vplus
    d = Q(len(A), len(host))
    beta = Q(len(host), M)
    unit = d*d*beta
    g = range(M)
    X = [{x for x in A if (x+h) % M in A} for h in g]
    Vh = [{y for y in V if (y-h) % M in V} for h in g]
    Zh = [{y for y in Vplus if (y-h) % M in Vplus} for h in g]
    Z = [len(x)/(M*unit) for x in X]
    moments = [sum(len(Vh[h])*Z[h]**j for h in g)/len(V)**2
               for j in range(n+r+1)]
    assert moments[0] == 1 and all(x > 0 for x in moments)
    assert all(b*b <= a*c for a, b, c in zip(moments, moments[1:], moments[2:]))

    def Y(s):
        return {y for y in V if all((u-y) % M in A for u in s)}

    def D(s):
        return Q(len(Y(s)), len(V))

    def T(s, h):
        B = Y(s)
        return {y for y in B if (y-h) % M in B}

    def prediction(s):
        B = Y(s)
        return [Q(sum((z-y) % M in A for y in B), len(B)) for z in g]

    def law(s, h):
        B = T(s, h)
        return [Q(sum((z-y) % M in X[h] for y in B), len(B)*len(X[h]))
                for z in g]

    # Count complete paths directly by latent point and allowed rows.
    counts = [Counter() for j in range(n+1)]
    joint = [Counter() for j in range(n+1)]
    for h in g:
        for y in Vh[h]:
            for a in product(X[h], repeat=n):
                s = tuple((x+y) % M for x in a)
                for j in range(n+1):
                    counts[j][s[:j]] += 1
                    joint[j][s[:j], h] += 1
    N = counts[0][()]
    assert N == len(V)**2*(M*unit)**n*moments[n]
    stats["latent_paths"] += N
    assert all(joint[0][(), h] == len(Vh[h])*len(X[h])**n for h in g)

    # H21 compared with the full joint counts, including all prefixes.
    for j in range(n+1):
        high_moment = 0
        for s, multiplicity in counts[j].items():
            B = Y(s)
            nu = [Q(len(T(s, h)), len(B)**2) for h in g]
            assert sum(nu) == 1
            C = sum(a*z for a, z in zip(nu, Z))
            assert C == sum(p*p for p in prediction(s))/(M*unit)
            prob_j = D(s)**2/((M*unit)**j * moments[j])
            prior_weight = sum(a*z**(n-j) for a, z in zip(nu, Z))
            assert Q(multiplicity, N)/prob_j == moments[j]*prior_weight/moments[n]
            high_moment += Q(multiplicity, N)*C**r
            for h in g:
                assert joint[j][s, h] == len(T(s, h))*len(X[h])**(n-j)
            stats["prefix_tests"] += 1
        assert high_moment <= moments[n+r]/moments[n]

    # Direct product formula H23, plus counting with empirical step caps.
    threshold = Q(5, 4)*d
    step = {}
    max_low = max_all = 0
    for j in range(n):
        for s in counts[j]:
            P = prediction(s)
            step[s] = P
            max_low = max(max_low, sum(x*x for x in P if x <= threshold)/(M*unit))
            max_all = max(max_all, sum(x*x for x in P)/(M*unit))
    hits = Counter()
    for s, c in counts[n].items():
        factors = [step[s[:j]][s[j]] for j in range(n)]
        assert Q(c, N) == prod(x*x/(M*unit) for x in factors)/moments[n]
        hits[sum(x > threshold for x in factors)] += c
        # H15 conversion between terminal and reference point masses.
        for h in g:
            if Zh[h]:
                ratio = Q(joint[n][s, h], c)/Q(len(Zh[h]), len(Vplus)**2)
                expected = Q(len(T(s, h)), len(Zh[h]))*Q(len(Vplus), len(V))**2/D(s)**2
                assert ratio == expected
        stats["terminal_paths"] += 1
    for i in range(n+1):
        assert Q(hits[i], N)*moments[n] <= comb(n, i)*max_low**(n-i)*max_all**i

    # One fixed perturbation of an idempotent kernel is used at every prefix.
    # Projection to a subgroup makes the signed interpolation kernel exact.
    J = [int((3*x) % M == 0) for x in g]
    J = normalized(J)
    assert conv(J, J) == J
    error = Q(1, 100)
    kappa = [(1-error)*x+error*int(i == 0) for i, x in enumerate(J)]
    alpha = Q(1, 2)
    cap = 2*d
    tests = {}
    max_hit = 0
    for s, P in step.items():
        E = [int(x > threshold) for x in P]
        G = conv(E, J)
        F = [int(x >= alpha/64 and y <= cap) for x, y in zip(G, P)]
        tests[s] = E, F
        # The unsigned model is G=1_E*mu_J, an upper envelope of (H27).
        Psm = conv(P, J)
        assert all(x <= y/threshold for x, y in zip(G, Psm))
        hit_integral = sum(p*p*f for p, f in zip(P, F))/(M*unit)
        for k in (2, 3):
            bound = (cap**2/unit)*(64/alpha)**k*sum((x/threshold)**k for x in Psm)/M
            assert hit_integral <= bound
            stats["moment_checks"] += 1
        max_hit = max(max_hit, hit_integral)
    fixed_hits = Counter()
    for s, c in counts[n].items():
        fixed_hits[sum(tests[s[:j]][1][s[j]] for j in range(n))] += c
    for i in range(n+1):
        assert Q(fixed_hits[i], N)*moments[n] <= comb(n, i)*max_hit**i*max_all**(n-i)

    for h in g:
        Nh = joint[0][(), h]
        if not Nh:
            continue
        # H32 is a conditional survival moment with no list dependence.
        true_survival = sum(c*len(T(s, h)) for (s, j), c in joint[n].items() if j == h)
        true_survival = Q(true_survival, Nh*len(Vh[h]))
        predicted = sum(Q(sum((x+y-z) % M in X[h] for x in X[h]), len(X[h]))**n
                        for y in Vh[h] for z in Vh[h])/len(Vh[h])**2
        assert true_survival == predicted
        stats["conditional_survival_moments"] += 1
        # Total variation after projection to each prefix is nondecreasing.
        # Check the last value against joint masses for all n side rows.
        previous = 0
        predictions = {}
        for j in range(n+1):
            shift_error = 0
            for s in counts[j]:
                c = joint[j][s, h]
                if not c:
                    continue
                p = law(s, h)
                assert sum(p) == 1
                if j < n:
                    assert p == [Q(joint[j+1][s+(z,), h], c) for z in g]
                after = conv(p, kappa)
                shift_error += Q(c, Nh)*tv(p, after)
                if j == n:
                    continue
                E, F = tests[s]
                G = conv(E, J)
                gmean = sum(x*y for x, y in zip(p, G))
                event_prob = sum(x*y for x, y in zip(p, E))
                assert event_prob <= gmean+tv(p, after)+error
                extreme = [int(x > cap) for x in step[s]]
                extreme_prob = sum(x*y for x, y in zip(p, extreme))
                smoothed_cap = max(conv([int(x in A) for x in g], J))
                assert extreme_prob <= smoothed_cap/cap+tv(p, after)+error
                hit_prob = sum(x*y for x, y in zip(p, F))
                assert hit_prob >= gmean-extreme_prob-alpha/64
                predictions[s] = event_prob, hit_prob
                stats["predictive_laws"] += 1
            assert previous <= shift_error
            previous = shift_error
        absolute = 0
        for s in counts[n]:
            masses = [Q(sum((z-y) % M in X[h] for y in T(s, h)), Nh*len(X[h]))
                      for z in g]
            absolute += tv(masses, conv(masses, kappa))
        assert absolute == previous

        for index in (0, 1):
            mean = square = offdiag = 0
            for s in counts[n]:
                c = joint[n][s, h]
                if not c:
                    continue
                centered = [tests[s[:j]][index][s[j]]-predictions[s[:j]][index]
                            for j in range(n)]
                mean += c*sum(centered)
                square += c*sum(centered)**2
                offdiag += c*(sum(centered)**2-sum(x*x for x in centered))
            assert mean == offdiag == 0 and square <= n*Nh
            stats["martingale_tests"] += 1

    # Group h by a coarse statistic. Evaluate the list/row information
    # and the independent-product probability used for a cover.
    labels = sorted({z for z in Z})
    weights = Counter()
    for (s, h), c in joint[n].items():
        weights[s, Z[h]] += c
    marginal = {z: sum(weights[s, z] for s in counts[n]) for z in labels}
    info = fsum(c/N*log(c*N/(counts[n][s]*marginal[z])) for (s, z), c in weights.items() if c)
    info_h = fsum(c/N*log(c*N/(counts[n][s]*joint[0][(), h])) for (s, h), c in joint[n].items() if c)
    success = independent = 0
    for (s, z), c in weights.items():
        if c*N > counts[n][s]*marginal[z]:
            success += Q(c, N)
            independent += Q(counts[n][s]*marginal[z], N*N)
    assert info_h+1e-10 >= info >= -1e-10
    if independent:
        assert info >= float(success)*log(1/float(independent))-log(2)-1e-10
    stats["information_checks"] += 1


def parameters(stats):
    assert Q(997, 1000)*Q(1008, 1000)*Q(999, 1000) > Q(1001, 1000)
    assert Q(1, 4)*Q(63, 64)-Q(4, 256)-Q(1, 64)-Q(1, 64) > Q(1, 32)
    assert Q(256, 10**5) < Q(1, 100)
    assert log(9)/2 > 1/4
    for eta in (Q(1, 100), Q(1, 8), Q(3, 16), Q(7, 32), Q(249, 1000)):
        theta = (Q(1, 4)-eta)/4
        assert eta+2*theta < Q(1, 4)
        assert Q(13, 4) < 3-eta+Q(1, 2)
        assert Q(5, 2) < 3-eta
        for logL in (10**7, 10**8, 10**9):
            # The factor of two below covers rounding down the order k.
            logv = float(eta)*logL+log(logL)
            logw = float(eta)*logL+3*log(logL)
            logk = float(Q(1, 2)-eta)*logL-1.5*log(logL)
            assert 2*logk+logw <= float(1-eta)*logL+1e-6
            assert logk+logw < logL
            alpha = 1/(256*logL)
            assert (log(1.01)+log1p(alpha)-alpha*log(alpha)
                    < (1-32*alpha*logL)*log(1.06))
            assert log(64/alpha) < float(theta)*logL/8
            assert log(4)+logw < logk-log(2)+log(float(theta)*logL/8)
            assert logv+log(4) < logk-log(2)+log(float(theta)*alpha*logL/128)
            assert ((logL/2-2)*log(9)+log(log(1.06)) > log(4)+logv)
            stats["parameter_checks"] += 1


def main():
    stats = Counter()
    cases = [
        (6, set(range(5)), {0, 1, 3}, {0, 1, 3}, set(range(6)), 3, 2),
        (9, set(range(9)), {0, 3, 6}, {0, 1, 3, 5, 7}, set(range(9)), 4, 3),
        (9, set(range(8)), {0, 1, 3, 4}, {0, 2, 3, 7}, set(range(8)), 3, 1),
        (15, set(range(10)), {1, 3, 5, 6}, {0, 1, 2}, {0, 1, 2, 3, 4}, 3, 2),
        (7, set(range(7)), {0, 2, 3}, {0, 1, 4}, set(range(7)), 4, 2),
    ]
    for case in cases:
        runs(*case, stats)
    parameters(stats)
    print(json.dumps({"status": "passed", "cyclic_examples": len(cases),
                      **stats}, sort_keys=True))


if __name__ == "__main__":
    main()
