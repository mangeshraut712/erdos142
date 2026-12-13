"""Offline finite checks for the row-information lemma, U75--U84.

All conditional laws are point masses, converted from the manuscript's
normalized densities. Logarithmic identities use prime valuations, hence
are exact. The numerical entropy bounds use decimal logarithms.
"""
from collections import Counter
from decimal import Decimal, getcontext
from fractions import Fraction as F
from functools import cache
from itertools import product
import json


getcontext().prec = 70
COUNTS = Counter()


def decimal(x):
    return Decimal(x.numerator)/x.denominator


@cache
def valuation(n):
    result = Counter()
    d = 2
    while d*d <= n:
        while n % d == 0:
            n //= d
            result[d] += 1
        d += 1
    if n > 1:
        result[n] += 1
    return result


def logadd(out, ratio, probability):
    assert ratio > 0
    ratio = F(ratio)
    for prime, exponent in valuation(ratio.numerator).items():
        out[prime] += probability*exponent
    for prime, exponent in valuation(ratio.denominator).items():
        out[prime] -= probability*exponent


def logvalue(weights):
    return sum((decimal(weight)*Decimal(p).ln() for p, weight in weights.items()),
               start=Decimal(0))


def mass(n, items):
    items = tuple(items)
    c = Counter(items)
    return tuple(F(c[x], len(items)) for x in range(n))


def convolve(a, b):
    n = len(a)
    assert n == len(b)
    return tuple(sum(a[y]*b[(x-y) % n] for y in range(n)) for x in range(n))


def entropy(p):
    return -sum(decimal(t)*decimal(t).ln() for t in p if t)


def averages(x, test):
    return sum(a*b for a, b in zip(x, test))


def check_walk(carrier, tset, noise, event):
    """Construct the U37 transition, then check U81 before clipping."""
    n = len(carrier)
    g = range(n)
    w = {0, 1, n-1}
    ell = 2
    step = [F()]*n
    refreshed = Counter()
    states = len(w)*len(tset)**ell
    for y in product(tset, repeat=ell):
        for v in w:
            observed = tuple((i+v) % n for i in y)
            u = [s for s in w if all((i-s) % n in tset for i in observed)]
            assert v in u
            for vv in u:
                delta = (vv-v) % n
                yy = tuple((i-vv) % n for i in observed)
                assert all((j+delta-i) % n == 0 for i, j in zip(y, yy))
                probability = F(1, states*len(u))
                step[delta] += probability
                refreshed[yy] += probability
    assert len(refreshed) == len(tset)**ell
    assert all(p == F(1, len(tset)**ell) for p in refreshed.values())
    assert sum(step) == 1 and all(step[x] == step[-x] for x in g)
    unshifted = convolve(carrier, mass(n, tset))
    noisy = convolve(unshifted, noise)
    start = averages(noisy, event)
    m = 3
    moved = carrier
    for _ in range(m):
        moved = convolve(moved, step)
        noisy = convolve(noisy, step)
    end = averages(noisy, event)
    assert noisy == convolve(convolve(moved, mass(n, tset)), noise)
    assert decimal((start-end)**2) <= (entropy(moved)-entropy(carrier))*m/(2*ell) + Decimal('1e-54')
    assert all(averages(convolve(unshifted, mass(n, [z])), event)
               == sum(unshifted[i]*event[(i+z) % n] for i in g) for z in g)
    assert start == sum(noise[z]*sum(unshifted[i]*event[(i+z) % n] for i in g)
                        for z in g)
    COUNTS["translated_walks"] += 1
    COUNTS["moving_walks"] += int(start != end)


def model(n, occupied, region, v, q):
    g = range(n)
    occupied, region, v = map(set, (occupied, region, v))
    assert occupied <= region and v == {(-y) % n for y in v}
    row_space = {(x-y) % n for x in region for y in v}
    d = F(len(occupied), len(region))
    beta = F(len(region), n)
    ah = [tuple(i for i in occupied if (i-h) % n in occupied) for h in g]
    chi = [F(len(a), n) for a in ah]
    z = [c/(d**2*beta) for c in chi]

    @cache
    def yset(rows):
        return tuple(y for y in v if all((i+y) % n in occupied for i in rows))

    def difference(points):
        return Counter((i-j) % n for i in points for j in points)

    # Indexed tuple counts in the two-point law at all required orders.
    count = [sum(len(yset(rows))**2 for rows in product(g, repeat=j)) for j in range(q+2)]
    for j in range(q+2):
        assert count[j] == sum(w*len(ah[h])**j for h, w in difference(v).items())
    b = F(count[q+1], n*count[q])/(d*d*beta)
    total = F()
    by_h = Counter()
    joint_information, marginal_entropy = Counter(), Counter()
    walks = 0
    for rows in product(g, repeat=q):
        y = yset(rows)
        if not y:
            continue
        p = tuple(F(len(yset(rows+(x,))), len(y)) for x in g)
        integral = sum(i*i for i in p)/n
        c = integral/(d*d*beta)
        nu = {h: F(w, len(y)**2) for h, w in difference(y).items()}
        assert c == sum(nu[h]*z[h] for h in nu)
        prob_rows = F(len(y)**2, count[q])*c/b
        direct = sum(len(yset(rows+(x,)))**2 for x in g)
        assert prob_rows == F(direct, count[q+1])
        total += prob_rows
        prior = {h: nu[h]*z[h]/c for h in nu if z[h]}
        assert sum(prior.values()) == 1
        pi = tuple(value**2/(n*integral) for value in p)
        assert pi == tuple(F(len(yset(rows+(x,)))**2, direct) for x in g)
        for x in g:
            if pi[x]:
                assert x in row_space
                logadd(marginal_entropy, len(row_space)*pi[x], prob_rows*pi[x])
        sigma, translated = {}, {}
        for h, ph in prior.items():
            by_h[h] += prob_rows*ph
            t = [i for i in y if (i-h) % n in y]
            xlaw, tlaw = mass(n, ah[h]), mass(n, [(-i) % n for i in t])
            sigma[h] = convolve(xlaw, tlaw)
            noise = mass(n, (0, (h+sum(rows)) % n, (2*h+1) % n))
            translated[h] = convolve(sigma[h], noise)
            # The second calculation enumerates all possible pairs and row offsets.
            assert sigma[h] == mass(n, ((x-i) % n for x in ah[h] for i in t))
            if walks < 25 and len(t) > 1:
                check_walk(xlaw, {(-i) % n for i in t}, noise, tuple(a > d for a in p))
                walks += 1
            for x in g:
                if not sigma[h][x]:
                    continue
                yy = yset(rows+(x,))
                ratio = sigma[h][x]/pi[x]
                assert direct*ph*sigma[h][x] == difference(yy)[h]
                assert ratio*ph == F(difference(yy)[h], len(yy)**2)
                logadd(joint_information, ratio, prob_rows*ph*sigma[h][x])
                COUNTS["posterior_ratios"] += 1
        assert all(sum(prior[h]*sigma[h][x] for h in prior) == pi[x] for x in g)
        # Finite clipping tests with small likelihood thresholds, including
        # adaptive translations whose marginal is not presumed unchanged.
        for laws in (sigma, translated):
            new_pi = tuple(sum(prior[h]*laws[h][x] for h in prior) for x in g)
            assert sum(new_pi) == 1
            disturbance = sum(abs(i-j) for i, j in zip(pi, new_pi))
            cutoff = F(3, 2)
            comparison = sum(new_pi[x] for x in g if new_pi[x] > 2*pi[x])
            assert comparison <= 2*disturbance
            for x in g:
                large = [h for h in prior if laws[h][x] > cutoff*new_pi[x]]
                assert sum(prior[h] for h in large)*cutoff <= 1
                COUNTS["nonempty_concentrations"] += int(bool(large))
            for h, prob in laws.items():
                upper = F(3, 2)
                reject = [x for x in g if prob[x] > cutoff*new_pi[x] or new_pi[x] > 2*pi[x]]
                loss = sum(prob[x] for x in reject)
                clip = tuple(F() if x in reject or p[x] > upper*d else prob[x] for x in g)
                assert n*max(clip) <= 2*cutoff*upper**2/(beta*c)
                assert 1-sum(clip) <= loss + sum(prob[x] for x in g if p[x] > upper*d)
                COUNTS["clipping_checks"] += 1
        COUNTS["row_prefixes"] += 1
    assert total == 1
    # Independently generate the one-hidden-point process using fixed h.
    telescoped, final = Counter(), Counter()
    for h, ph in by_h.items():
        vh = [y for y in v if (y-h) % n in v]
        assert ph == F(len(vh)*len(ah[h])**(q+1), count[q+1])
        earlier = Counter()
        for j in range(q+1):
            next_entropy, change = Counter(), Counter()
            total_prob = F()
            for prefix in product(g, repeat=j):
                hidden = [y for y in vh if all((s+y) % n in ah[h] for s in prefix)]
                if not hidden:
                    continue
                pp = F(len(hidden), len(vh)*len(ah[h])**j)
                total_prob += pp
                for x in g:
                    compatible = [y for y in hidden if (x+y) % n in ah[h]]
                    if not compatible:
                        continue
                    conditional = F(len(compatible), len(hidden)*len(ah[h]))
                    logadd(next_entropy, len(row_space)*conditional, pp*conditional)
                    if j:
                        prior_y = [y for y in vh
                                   if all((s+y) % n in ah[h] for s in prefix[:-1])]
                        loaded = sum((x+y) % n in ah[h] for y in prior_y)
                        ratio = F(len(compatible)*len(prior_y), len(hidden)*loaded)
                        logadd(change, ratio, pp*conditional)
            assert total_prob == 1
            term = change if j else next_entropy
            assert logvalue(term) >= -Decimal('1e-55')
            for prime, weight in term.items():
                telescoped[prime] += ph*weight
            if j:
                assert all(earlier[t]+change[t] == next_entropy[t]
                           for t in set(earlier)|set(next_entropy)|set(change))
                COUNTS["one_point_updates"] += 1
            earlier = next_entropy
        for t, w in earlier.items():
            final[t] += ph*w
    assert telescoped == final
    for prime in set(final)|set(joint_information)|set(marginal_entropy):
        assert final[prime] == joint_information[prime]+marginal_entropy[prime]
    assert logvalue(joint_information) >= -Decimal('1e-55')
    COUNTS["entropy_identities"] += 1
    COUNTS["models"] += 1


def parameters():
    for gamma in (F(1, 3), F(1, 4), F(1, 7), F(1, 12)):
        rho = F(1, 10**5)
        j0 = -((-2)//gamma)+1
        kappa = rho*F(1, 8)**j0/16
        eps = kappa/10**7
        eta = F(1, 10**6)
        ratio = (1+eta)/(1-eta)
        assert F(1, 1000)/(1+12*eta)-16*eps*ratio > F(9, 10000)
        assert 3*rho+16*eps*ratio/kappa < F(9, 10000)
        assert F(7, 8)-F(3, 16) == F(11, 16)
        # Take log L as input. This avoids large powers of L in the test.
        for logl in (Decimal(5000), Decimal(6000)):
            g = decimal(gamma)
            v0 = g*logl-logl.ln()
            exponent = logl*g/2
            levels = [min(logl, v0.ln()+i*exponent) for i in range(j0+1)]
            assert levels[-1] == logl
            assert all(hi-lo <= exponent+Decimal('1e-60') for lo, hi in zip(levels, levels[1:]))
            assert v0/2 + (2*decimal(kappa)*Decimal('0.999')).ln() > 0
            assert exponent < logl*g-logl.ln()
            COUNTS["rank_cost_tests"] += 1
    assert F(1, 5+F(1, 4)) == F(4, 21) and F(1, 5+F(1, 3)) == F(3, 16)


def main():
    for args in ((5, (0, 1, 3), range(5), range(5), 1),
                 (7, (0, 1, 3), range(7), range(7), 2),
                 (7, (0, 1, 3, 5), range(7), (0, 1, 6), 3),
                 (9, (0, 2, 3, 7), (0, 1, 2, 3, 6, 7, 8), (0, 1, 8), 2),
                 (9, (0, 3, 6), range(9), range(9), 2)):
        model(*args)
    parameters()
    assert COUNTS["nonempty_concentrations"] and COUNTS["moving_walks"]
    print(json.dumps(dict(COUNTS), sort_keys=True))


if __name__ == "__main__":
    main()
