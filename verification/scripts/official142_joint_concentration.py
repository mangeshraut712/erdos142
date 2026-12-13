#!/usr/bin/env python3
"""Exact checks for spreading and quantile selection in H9--H13."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
import json

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def subsets(points):
    for size in range(1, len(points)+1):
        yield from combinations(sorted(points), size)


def spread(p, edges):
    # Reserve the neighbors of a most congested subset, then repeat.
    left, used, u = set(p), set(), {}
    while left:
        def pressure(s):
            new = set.union(*(edges[x] for x in s)) - used
            assert new
            return sum(p[x] for x in s)/len(new), len(s), s
        level, _, chosen = max(map(pressure, subsets(left)))
        new = set.union(*(edges[x] for x in chosen)) - used
        u.update(dict.fromkeys(new, level))
        left.difference_update(chosen)
        used.update(new)
    # Independent feasibility test by augmenting paths.
    assert sum(u.values()) == 1 and max(u.values()) <= max(p.values())
    src, sink, graph = "input", "output", {}
    def edge(a, b, amount):
        graph.setdefault(a, {})[b] = amount
        graph.setdefault(b, {})[a] = F(0)
    for x in p:
        edge(src, (0, x), p[x])
        for y in edges[x]:
            edge((0, x), (1, y), F(1))
    for y in u:
        edge((1, y), sink, u[y])
    total = F(0)
    while total < 1:
        back, queue = {src: None}, [src]
        for a in queue:
            for b, residual in graph[a].items():
                if b not in back and residual > 0:
                    back[b] = a
                    queue.append(b)
            if sink in back:
                break
        assert sink in back
        path, b = [], sink
        while b != src:
            path.append((back[b], b))
            b = back[b]
        amount = min(graph[a][b] for a, b in path)
        total += amount
        for a, b in path:
            graph[a][b] -= amount
            graph[b][a] += amount
    c = {x: min(u[y] for y in edges[x]) for x in p}
    # The gradient of squared load has nonnegative pairing with any
    # feasible variation, by the following identity.
    assert sum(p[x]*c[x] for x in p) == sum(y*y for y in u.values())
    flow = {(x, y): graph[(1, y)][(0, x)] for x in p for y in edges[x]}
    assert all(t == 0 or c[x] == u[y] for (x, y), t in flow.items())
    for t in set(c.values()):
        hot = {x for x in p if c[x] >= t}
        region = set.union(*(edges[x] for x in hot))
        assert len(region)*t <= 1
        cold = {x for x in p if c[x] <= t}
        mass = sum(p[x] for x in cold)
        conditional = Counter()
        for (x, y), v in flow.items():
            if x in cold:
                conditional[y] += v/mass
        assert sum(conditional.values()) == 1
        assert max(conditional.values()) <= min(t, max(p.values()))/mass
    return len(set(c.values()))


def check_spread(out):
    for n in range(1, 7):
        for support in subsets(range(n)):
            for shifts in subsets(range(n)):
                if 0 not in shifts:
                    continue
                neighbors = {x: {(x+d) % n for d in shifts} for x in support}
                for weights in (dict.fromkeys(support, 1), {x: x+1 for x in support}):
                    p = {x: F(w, sum(weights.values())) for x, w in weights.items()}
                    levels = spread(p, neighbors)
                    out["laws"] += 1
                    out["multiple_levels"] += int(levels > 1)


def quantiles(p, k, reverse=False):
    run, q = F(0), []
    for x in sorted(p, reverse=reverse):
        run += p[x]
        while len(q) < k and run*k >= len(q)+1:
            q.append(x)
    assert len(q) == k
    return set(q)


def check_rectangles(out):
    # Independent score laws with ties, including atoms larger than 1/k.
    for weights in product(range(1, 4), repeat=4):
        p = {x: F(w, sum(weights)) for x, w in zip((1, 2, 4, 9), weights)}
        b = {x: F(w, sum(weights)) for x, w in zip((1, 3, 5, 7), weights[::-1])}
        pairs = {(x, y): p[x]*b[y] for x in p for y in b}
        for k in (2, 3, 7, 32):
            low, high = quantiles(p, k), quantiles(p, k, True)
            for t in sorted({x*y for x in p for y in b}):
                blocks = [{(x, y) for x in p for y in b if x <= a and a*y <= t}
                          for a in low]
                tops = [{(x, y) for x in p for y in b if x >= a and a*y > t}
                        for a in high]
                for rectangles, flag in ((blocks, True), (tops, False)):
                    cover = set.union(*rectangles)
                    goal = {(x, y) for x in p for y in b if (x*y <= t) == flag}
                    assert cover <= goal
                    for y in b:
                        missing = sum(p[x] for x in p if (x, y) in goal-cover)
                        assert k*missing <= 1
                    assert k*sum(pairs[z] for z in goal-cover) <= 1
                    out["quantile_covers"] += 1
                if k == 32:
                    event = {z for z in pairs if sum(z) >= 6}
                    def weight(rect):
                        return sum(pairs[z] for z in event & rect)
                    a = F(1, 4)
                    if weight(set(pairs)) >= a and max(map(weight, blocks)) < a/(8*k):
                        assert max(map(weight, tops)) >= a/(2*k)
                        out["large_rectangles"] += 1


def check_enlargement(out):
    for n in (29, 47, 53):
        # A positive average of translates of a tent function on a cycle.
        f = [max(F(0), 1-F(min(i, n-i), 10)) for i in range(n)]
        g = [sum(f[(i+j) % n] for j in (-1, 0, 1))/3 for i in range(n)]
        high = {i for i in range(n) if g[i] >= F(4, 5)}
        region = {(i+x+y) % n for i in high for x in (-1, 0, 1) for y in (-1, 0, 1)}
        assert len(region) > len(high) > 0 and all(g[i] >= F(3, 5) for i in region)
        for k in range(1, 13):
            assert len(region)*F(3, 5)**k <= sum(y**k for y in g) <= sum(y**k for y in f)
            out["enlargements"] += 1


if __name__ == "__main__":
    results = Counter()
    check_enlargement(results)
    check_spread(results)
    check_rectangles(results)
    assert all(results[key] for key in ("multiple_levels", "large_rectangles"))
    print(json.dumps(results, sort_keys=True))
