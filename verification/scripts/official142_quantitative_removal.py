"""Finite checks for R7--R14. No construction of the huge K_d is required."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
import json
from math import factorial, gcd, log, prod
from random import Random


def faces(k):
    return [f for i in range(1, k) for f in combinations(range(k), i)]


def project(x, f):
    return tuple(x[i] for i in f)


def mean(v):
    v = list(v)
    return sum(v, F(0)) / len(v)


def margins():
    count = 0
    for k in range(3, 10):
        h = 2**k
        eta, zeta = F(1, 1024*h**3), F(1, 8*h)
        for B in (2, 3, 5, 16, 128):
            T = 4*h*(B-1).bit_length() / eta**2
            assert T.denominator == 1 and T*eta**2/4 >= h*log(B)
            for C in (B, B+1, B**2):
                theta = F(1, 32*h**2*C**2)
                delta = theta**(2*h)
                bits = 16*B / delta**2
                assert bits.denominator == 1 and bits > 16*B
                assert C**(h+1)*delta <= theta
                assert h*(h*eta+C*C*theta+eta/zeta+h*C**(h+1)*delta) < 1
                assert (1-h*zeta)*theta**h-h*(h+1)*delta >= theta**h/2
                count += 1
    return count


def diagonal():
    count = 0
    for k in (3, 4, 5):
        for m in range(2, 10):
            if gcd(m, factorial(k-1)) != 1:
                continue
            A = {i*i % m for i in range(m)}
            a = F(len(A), m)
            base, star = Counter(), []
            for x in product(range(m), repeat=k):
                b, t = sum(i*xi for i, xi in enumerate(x)) % m, sum(x) % m
                base[b, t] += 1
                if not t and b in A:
                    star.append(x)
            assert len(base) == m*m and set(base.values()) == {m**(k-2)}
            for f in faces(k):
                marginal = Counter(project(x, f) for x in star)
                for y in product(range(m), repeat=len(f)):
                    density = F(marginal[y]*m**len(f), len(star))
                    expected = 1
                    if len(f) == k-1:
                        j, = set(range(k)).difference(f)
                        L = sum((i-j)*xi for i, xi in zip(f, y)) % m
                        expected = int(L in A)/a
                    assert density == expected
                    count += 1
    return count


def refinement():
    # All binary indicators on six points, including empty cells of a color.
    count = 0
    for a in product(range(2), repeat=6):
        if not any(a):
            continue
        for old in ((0,)*6, (0, 0, 0, 1, 1, 1)):
            for bit in product(range(2), repeat=6):
                new = tuple(zip(old, bit))
                def cond(keys):
                    return [mean(y for y, j in zip(a, keys) if i == j) for i in keys]
                p, q = cond(old), cond(new)
                g = [y*u/v if v > u else y+(1-y)*(u-v)/(1-v) if v < u else y
                     for y, u, v in zip(a, p, q)]
                assert all(0 <= t <= 1 for t in g)
                for j in set(new):
                    assert sum(t-u for t, u, i in zip(g, p, new) if i == j) == 0
                change = mean(abs(v-u) for u, v in zip(p, q))
                assert mean(abs(y-t) for y, t in zip(a, g)) == change
                mass = mean(a)
                quadratic = mean((v-u)**2/(v+u) if v+u else 0 for u, v in zip(p, q))
                assert 2*mass*quadratic >= change**2
                entropy = mean(v*log(v/u) if v else 0 for u, v in zip(p, q))
                assert entropy+1e-12 >= quadratic/2
                count += 1
    return count


@lru_cache(None)
def cuts(m, d):
    # The full list of distinct intersections of codimension-one cylinders.
    xs = list(product(range(m), repeat=d))
    tests = {frozenset(range(len(xs)))}
    for j in range(d):
        atoms = defaultdict(set)
        for i, x in enumerate(xs):
            atoms[x[:j]+x[j+1:]].add(i)
        family = [frozenset().union(*s) for r in range(len(atoms)+1)
                  for s in combinations(atoms.values(), r)]
        tests = {t & u for t in tests for u in family}
    return tests


def counting(k, m, noise, rng):
    fs = faces(k)
    xs = list(product(range(m), repeat=k))
    sub = {f: [e for e in fs if set(e) < set(f)] for f in fs}
    labels, p, b, r = {}, {}, {}, {}
    delta = F(0)
    for f in fs:
        top = len(f) == k-1
        alphabet = (1,) if top else (0, 1)
        pts = list(product(range(m), repeat=len(f)))
        color = {x: rng.randrange(2) for x in pts}
        if top:
            color[pts[0]] = 1
        labels[f] = [color[project(x, f)] for x in xs]
        cells = defaultdict(list)
        for i in range(len(xs)):
            cells[tuple(labels[e][i] for e in sub[f])].append(i)
        for c in alphabet:
            true = [int(t == c) for t in labels[f]]
            p[f, c] = [None]*len(xs)
            for ids in cells.values():
                value = mean(true[i] for i in ids)
                for i in ids:
                    p[f, c][i] = value
            bump = {x: rng.randrange(2) for x in pts}
            g = [(1-noise)*v+noise*bump[project(x, f)] for x, v in zip(xs, p[f, c])]
            b[f, c] = [min(y, t) for y, t in zip(true, g)]
            r[f, c] = [t-y for t, y in zip(g, b[f, c])]
            residual = {project(x, f): t-v for x, t, v in zip(xs, g, p[f, c])}
            err = [residual[x] for x in pts]
            if any(err):
                delta = max(delta, max(abs(sum(err[i] for i in cut))/F(len(pts))
                                       for cut in cuts(m, len(f))))
    assert 0 <= delta <= noise
    if noise:
        assert delta > 0
    seen, losses, totals = set(), {}, {}
    h = 2**k
    for i in range(len(xs)):
        pat = {f: labels[f][i] for f in fs}
        if any(len(f) == k-1 and pat[f] == 0 for f in fs):
            continue
        code = tuple(pat.values())
        if code in seen:
            continue
        seen.add(code)
        prob = {f: p[f, pat[f]][i] for f in fs}
        P = prod(prob.values())
        assert P > 0
        def integral(family, extra=None):
            return mean(prod(b[e, pat[e]][j] for e in family) *
                        (1 if extra is None else r[extra, pat[extra]][j])
                        for j in range(len(xs)))
        subtract = F(0)
        for f in fs:
            family = sub[f]+[f]
            Pf = prod(prob[e] for e in family)
            Df = integral(sub[f], f)
            assert integral(family) <= Pf+h*delta
            subtract += Df/Pf
            key = (f, tuple(pat[e] for e in family))
            losses[key], totals[key] = Df, Pf
        actual = integral(fs)
        assert P*(1-subtract)-h*(h+1)*delta <= actual <= P+h*delta
    assert seen
    for f in fs:
        assert sum(v for (e, _), v in totals.items() if e == f) <= 1
        assert sum(v for (e, _), v in losses.items() if e == f) <= sum(
            mean(v) for (e, _), v in r.items() if e == f)
    return len(seen)


if __name__ == "__main__":
    rng = Random(142)
    tested = [sum(counting(k, m, t, rng) for k, m in ((3, 3), (4, 2))
                  for _ in range(24)) for t in (F(0), F(1, 2**30))]
    print(json.dumps(dict(threshold_margins=margins(), diagonal_fibres=diagonal(),
                          entropy_refinements=refinement(), patterns_zero_cut=tested[0],
                          patterns_nonzero_cut=tested[1]), sort_keys=True))
