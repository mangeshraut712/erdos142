"""Audit the positive certificate with unbounded Python integers, no optimizer.
Every inequality is recomputed directly from weights.txt. No iteration is assumed.
"""
from pathlib import Path
from fractions import Fraction
from itertools import product
import json
import sys

if not __debug__:
    sys.exit("Assertions must be enabled. Run without -O.")

B = 360
edges = [540 + 6*j for j in range(11)] + [720]
bins = range(len(edges)-1)
high = 3*B//4
weights = [list(map(int, row.split())) for row in
           Path(__file__).with_name("weights.txt").read_text().splitlines()]
assert len(weights) == len(bins)**2
assert all(len(row) == B and min(row) > 0 for row in weights)
G = {(a, b): weights[11*a+b] for a, b in product(bins, repeat=2)}
star = list(map(max, zip(*weights)))


def ceildiv(x, y):
    return -(-x//y)


def ceiling(q):
    return ceildiv(q.numerator, q.denominator)


def whole_range(lo, hi):
    # closed argument interval; if an endpoint gives a zero remainder it costs 0
    assert 0 <= lo < hi
    return max(star[j%B] for j in range(int(lo*B), ceiling(hi*B)))


def control(b, f):
    """Return rows U indexed by h. Direct maxima over all auxiliary cells."""
    g = G[b, f]
    c = Fraction(edges[b]*edges[f], B**2)
    d = Fraction(edges[b+1]*edges[f+1], B**2)
    first = [whole_range(c*i/B, d*(i+1)/B) for i in range(high)]
    costs = {}
    for r in range(3*B//2, 2*B):
        if d*(r+1) > 4*B:
            break
        left = whole_range(c*(r-B)/B, d*(r+1-B)/B)
        right = whole_range(2-d*(r+1)/(2*B), 2-c*r/(2*B))
        costs[r] = left + 2*right
    pairs = {i: [(max(g[(2*l)%B],g[(2*l+1)%B])+1)//2 +
                 max(g[i-l-1],g[i-l]) for l in range(high, i)]
             for i in range(high+1, B)}
    U = {}
    for h in range(3*B//2, 2*B):
        row = g.copy()
        if h in costs:
            penalty = max(costs[r] for r in range(3*B//2, h+1))
            for i in range(high):
                bound = ceildiv((first[i]*B + (i+1)*penalty)*c.denominator,
                                B*c.numerator)
                row[i] = min(row[i], bound)
        for i in range(h//2+1, B):
            row[i] = min(row[i], max(pairs[i][:h//2-high+1]))
        U[h] = row
    return U


def check():
    intervals = {h: [tuple(j%B for j in range(i*h//B,ceildiv((i+1)*(h+1),B)))
                     for i in range(B)] for h in range(3*B//2,2*B)}
    worst = Fraction(0)
    gap = None
    branches = 0
    for b in bins:
        U = [control(b, f) for f in bins]
        for a in bins:
            T = [0]*B
            for h in range(edges[a], edges[a+1]):
                for tables in U:
                    row = tables[h]
                    slope = row[2*B-1-h]
                    for i, js in enumerate(intervals[h]):
                        term = B*max(row[j] for j in js) + (i+1)*slope
                        T[i] = max(T[i], ceildiv(term, h))
                        branches += 1
            for i, (t, g) in enumerate(zip(T, G[a, b])):
                assert 2000*t < 1991*g, (a,b,i,t,g)
                margin = 1991*g - 2000*t
                gap = margin if gap is None else min(gap, margin)
                worst = max(worst, Fraction(t, g))
    # This proves the convergence condition gamma * 8**(1/512) < 1.
    assert 8*1991**512 < 2000**512
    flat = [v for row in weights for v in row]
    assert (len(flat),sum(flat),min(flat),max(flat),gap) == (
        43560,29385193746,34637,1178132,79432)
    return {"status":"PASS","entries":len(flat),"sum":sum(flat),"min":min(flat),
            "max":max(flat),"branches":branches,"minimum_margin":gap,
            "worst_ratio":str(worst),"contraction":"1991/2000","exponent":"1/512"}


if __name__ == "__main__":
    print(json.dumps(check(), indent=2, sort_keys=True))
