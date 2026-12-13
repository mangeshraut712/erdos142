#!/usr/bin/env python3
"""Exact checks for the exterior intervals, covers and sparse rounding."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
import json


def free_sets(n):
    pool = [()]
    yield pool
    for t in range(n):
        pool = pool + [B+(t,) for B in pool
                       if not any(2*b-t in B for b in B)]
        yield pool


def bipartite(graph, capacity):
    owner = {}

    def place(t, seen):
        for b in graph[t]:
            for i in range(capacity):
                right = (b, i)
                if right in seen:
                    continue
                seen.add(right)
                if right not in owner or place(owner[right], seen):
                    owner[right] = t
                    return True
        return False

    return sum(place(t, set()) for t in graph)


def checks(counts):
    pools = list(free_sets(16))
    r = [max(map(len, pool)) for pool in pools]
    for n in range(1, 10):
        m = r[n]
        for B in pools[n]:
            reps = {u: [(a, b) for a in B for b in B if 2*b-a == n-1+u]
                    for u in range(1, n+1)}
            for L in range(1, min(n, 16-n)+1):
                D = r[n+L]-len(B)
                Q = (n+(L-1)//2+m-1)//m
                missing = sum(not reps[u] for u in range(1, L+1))
                for J in range(1, L.bit_length()+1):
                    assert missing <= L//(2**J)+J*Q*D
                    counts["intervals"] += 1
                    counts["exact_plateaus"] += D == 0
                start = L//2+1
                U = range(start, L+1)
                assert L < 2*start
                for x in B:
                    for t in U:
                        assert 2*(n-1+t)-x > n-1+L
                for role in range(2):
                    graph = {t: {edge[role] for edge in reps[t]} for t in U}
                    assert bipartite(graph, Q) >= len(U)-Q*D
                    for root in B:
                        alt = {t: V-{root} for t, V in graph.items() if root in V}
                        assert bipartite(alt, 1) >= len(alt)-D-1
                        counts["alternatives"] += 1
                # For each cover test the largest set for which it is a cover,
                # and its largest progression-free subset.
                for mask in range(1 << len(B)):
                    C = {x for i, x in enumerate(B) if mask >> i & 1}
                    S = {t for t in U if all(a in C or b in C for a, b in reps[t])}
                    assert (len(C)+D)*(n+(len(U)-1)//2) >= m*len(S)
                    independent = max(len({start+x for x in Z} & S)
                                      for Z in pools[len(U)])
                    assert len(C)+D >= independent
                    counts["covers"] += 1
                if len(B) == m:
                    for values in product(range(3), repeat=m):
                        x = dict(zip(B, values))
                        for y in (1, 2, 3):
                            cost = sum(min([y]+[x[a]+x[b] for a, b in reps[t]])
                                       for t in U)
                            assert cost <= Q*(2*sum(values)+D*y)
                            counts["price_vectors"] += 1


def null_vector(rows, n):
    """A nonzero rational kernel vector by elimination."""
    pivots = {}
    for row in rows:
        v = list(map(F, row))
        for p, u in pivots.items():
            if v[p]:
                v = [x-v[p]*y for x, y in zip(v, u)]
        p = next((i for i, x in enumerate(v) if x), None)
        if p is not None:
            pivots[p] = [x/v[p] for x in v]
    assert len(pivots) < n
    z = [F(0)]*n
    z[next(i for i in range(n) if i not in pivots)] = F(1)
    for p, row in reversed(list(pivots.items())):
        z[p] = -sum(x*y for x, y in zip(row, z))
    assert all(not sum(x*y for x, y in zip(row, z)) for row in rows)
    return z


def rounding_example(counts, N, with_dummy):
    # A synthetic family of pairs on a cycle. Uniform initial masses
    # on a regular graph attain equality in the row count without dummies.
    B = range(N)
    x = {}
    for t in B:
        choices = [(t, (t+1) % N), ((t+2) % N, (t+3) % N)]
        if with_dummy:
            choices.append(())
        for edge in choices:
            x[t, edge] = F(1, len(choices))

    def loads():
        return {a: sum(v for (t, e), v in x.items() if a in e) for a in B}

    def missing():
        return sum(v for (t, e), v in x.items() if not e)

    initial = loads()
    while True:
        keys = [k for k in x if 0 < x[k] < 1]
        if not keys:
            break
        units = sorted({t for t, e in keys})
        heavy = [a for a in B if sum(1-x[k] for k in keys if a in k[1]) >= 2]
        rows = [[t == u for t, e in keys] for u in units]
        rows.extend([a in e for t, e in keys] for a in heavy)
        assert len(rows) <= len(keys)
        counts["row_equalities"] += len(rows) == len(keys)
        z = null_vector(rows, len(keys))
        if sum(y for y, (t, e) in zip(z, keys) if not e) > 0:
            z = [-y for y in z]
        h = min(((1-x[k]) if y > 0 else -x[k])/y
                for y, k in zip(z, keys) if y)
        old = missing()
        for k, y in zip(keys, z):
            x[k] += h*y
        assert missing() <= old
        assert all(0 <= value <= 1 for value in x.values())
        counts["rounding_steps"] += 1
    assert all(sum(v for (t, e), v in x.items() if t == u) == 1 for u in B)
    assert all(v < initial[a]+2 for a, v in loads().items())


def main():
    counts = Counter()
    checks(counts)
    for N in range(4, 11):
        for dummy in (False, True):
            rounding_example(counts, N, dummy)
    assert counts["row_equalities"] > 0
    print(json.dumps(counts, sort_keys=True))


if __name__ == "__main__":
    main()
