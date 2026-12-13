"""Exact spot checks for (E11)-(E16). Only test E15 on certified examples.

The proof uses a compact minimization. The test does not invoke an optimizer.
For each retained center take rational trial weights h0/2. Check the path
inequality with its actual gradient always, and the final integration when
the exchange inequalities hold. Also test the heavy-label branch directly.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
import json

stats = Counter()


def check(A, modulus=0):
    def plus(x, y):
        return (x+y) % modulus if modulus else x+y

    def reps(h, sign=1):
        r = Counter()
        for x, y in product(h, repeat=2):
            r[plus(x, sign*y)] += h[x]*h[y]
        return r

    def energy(h):
        return sum(v*v for v in reps(h).values())

    def grad(h, y, sign=1):
        r = reps(h, sign)
        return sum(h[x]*r[plus(y, sign*x)] for x in h)

    def sizes(C):
        return sum(len(reps(dict.fromkeys(C, 1), j)) for j in (-1, 1))

    def witness(C):
        assert 4096*len(C)**2 >= alpha*m**2
        assert sizes(C)*alpha**3 <= 2**28*len(C)
        stats['witnesses'] += 1

    f = dict.fromkeys(A, 1)
    initial = F(energy(f), len(A))
    # Local deletion suffices to get (E13) and preserve the two parameters.
    while len(f) > 1:
        x = min(f, key=lambda y: grad(f, y))
        if 4*len(f)*grad(f, x) >= energy(f):
            break
        del f[x]
        stats['deletions'] += 1
    A = tuple(f)
    m = len(A)
    E = energy(f)
    alpha = F(E, m**3)
    assert alpha*m*m >= initial
    assert all(4*m*grad(f, y) >= E for y in A)
    R = {j: reps(f, j) for j in (-1, 1)}
    assert sum(v*v for v in R[-1].values()) == E
    heavy = {j: {d for d, v in r.items() if v*v*m > E} for j, r in R.items()}
    light = {j: sum(v*v for d, v in r.items() if d not in heavy[j])
             for j, r in R.items()}
    if all(4*v <= E for v in light.values()):
        D = heavy[-1]
        assert len(D) <= m
        bad = 0
        found = False
        for s in R[1]:
            B = [x for x in A if plus(s, -x) in f]
            b = {x: sum(plus(x, -y) not in D for y in B) for x in B}
            bad += sum(b.values())
            if s in heavy[1] and 3*sum(b.values()) <= len(B)**2:
                C = {x for x in B if 12*b[x] <= 5*len(B)}
                assert C == {plus(s, -x) for x in C}
                assert len(C)*5 >= len(B)
                assert sizes(C)*len(B) <= 12*len(D)**2
                witness(C)
                found = True
        assert found and bad == light[-1]
        stats['heavy'] += 1
        return

    for j, r in R.items():
        if 4*light[j] < E:
            continue
        stats['light_plus' if j == 1 else 'light_minus'] += 1
        g = Counter({d: F(v, m) for d, v in r.items() if d not in heavy[j]})
        H = {v: {x: g[plus(x, j*v)] for x in A if g[plus(x, j*v)]} for v in A}
        O = {(x, y): sum(h.get(x, 0)**2*h.get(y, 0)**2 for h in H.values())/F(m)
             for x, y in product(A, repeat=2)}
        cost = total = qualified = 0
        costs = reps({d: v*v for d, v in g.items()}, -1)
        for h0 in H.values():
            b = sum(h0.values())/F(m)
            V = sum(h0[x]**2*h0[y]**2/O[x, y] for x, y in product(h0, repeat=2))
            total += b
            cost += V
            if b < alpha/8 or V > (8*b/alpha)**4*m*m:
                continue
            qualified += 1
            h = {x: u/2 for x, u in h0.items()}
            B = sum(h.values())
            Q = energy(h)
            q = {y: grad(h, y) for y in h}
            assert Q == sum(h[y]*q[y] for y in h)
            assert sum(h[y]*grad(f, y) for y in h)**4 <= Q*E**3
            assert Q >= alpha*(b/8)**4*m**3
            for y in h:
                # Differentiate the quartic exactly by a symmetric stencil.
                def value(z):
                    return energy({**h, y: h[y]+z})
                assert value(-2)-8*value(-1)+8*value(1)-value(2) == 48*q[y]
                assert q[y] == grad(h, y, -1)
                stats['gradients'] += 1
            stationary = min(q.values()) == max(q.values())
            if stationary:
                assert all(q[y] >= Q/B for y in h)
                stats['exchange_certificates'] += 1
            delta = {x: h0[x]-h[x] for x in h}
            U = {y: sum(h[x]**2/O[x, y] for x in h) for y in h}
            assert sum(delta[y]**2*U[y] for y in h) <= V
            T = {y for y in h if delta[y]*U[y]*B <= 2*V}
            assert sum(delta[y] for y in T) >= B/2
            for sign in (1, -1):
                r0 = reps(h, sign)
                W = Counter()
                for s, d in product(r0, costs):
                    W[plus(s, sign*d)] += r0[s]**2*costs[d]
                assert sum(W.values()) == Q*sum(v*v for v in g.values())**2
                for y, z in product(T, repeat=2):
                    paths = m*sum(r0[plus(y, sign*x)]**2*O[x, z] for x in h)
                    w = W[plus(y, sign*z)]
                    assert w >= paths >= m*q[y]**2/U[z]
                    if stationary:
                        assert w >= m*Q**2*delta[z]/(2*B*V)
                    stats['ordered_path_checks'] += 1
            if stationary:
                last = mass = area = 0
                for t in sorted({delta[y] for y in T}):
                    C = {x for x in T if delta[x] >= t}
                    mass += len(C)*(t-last)
                    area += sizes(C)*(t-last)
                    last = t
                assert mass >= B/2 and area <= 4*B*V*alpha**2*m/Q
                witness(T)
        assert qualified and total == F(light[j], m*m)
        assert cost == m*sum(bool(v) for v in O.values())


def main():
    for p, n in ((0, 7), (6, 6), (7, 7)):
        for size in range(1, n+1):
            for A in combinations(range(n), size):
                check(A, p)
                stats['subsets'] += 1
    for A in ((0, 1, 3, 4, 12, 20), (0, 2, 3, 12, 14, 15),
              tuple(range(14))+(1000,), (0, 1, 3, 7, 12, 20, 30)):
        check(A)
        stats['additional_cases'] += 1
    check((*range(0, 14, 2), 1), 14)
    stats["additional_cases"] += 1
    for j, length in product(range(2, 5), range(4, 8)):
        A = [t*(2*length+1)**i for i in range(j) for t in range(1, length+1)]
        r = Counter(x+y for x, y in product(A, repeat=2))
        assert sum(v*v for v in r.values()) == (j*(2*length**3+length)//3
                                              + 2*j*(j-1)*length**2)
        stats['axis_examples'] += 1
    assert all(stats[k] for k in ('heavy', 'light_plus', 'light_minus',
                                  'exchange_certificates', 'deletions'))
    print(json.dumps(dict(stats), sort_keys=True))


if __name__ == '__main__':
    main()
