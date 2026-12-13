"""Integer models for the cyclic summands and parity discrepancy in (U93) onward."""
from collections import Counter
from itertools import product
from math import gcd, prod
import json

stats = Counter()


def label_tests(m, q):
    # y[0] is the lowest-degree bit. Leading fixed bits give the 1 in each dot.
    X, Y = range(1 << (m+q-1)), range(1 << m)
    z = [[sum((1 ^ (((x & (y << j)).bit_count()) & 1)) << j
              for j in range(q)) for y in Y] for x in X]
    for mask in range(1, 1 << q):
        cols = []
        for y in Y:
            coeff = 0
            for j in range(q):
                if mask >> j & 1:
                    coeff ^= y << j
            assert coeff < len(X)
            cols.append(coeff)
        assert len(set(cols)) == len(Y)
        for a, b in product(Y, repeat=2):
            inner = sum((-1)**((mask & (z[x][a]^z[x][b])).bit_count()) for x in X)
            assert inner == len(X)*int(a == b)
            stats['column_products'] += 1
    for y in range(1, len(Y)):
        assert set(Counter(row[y] for row in z).values()) == {len(X)//(1 << q)}
        stats['nonzero_label_histograms'] += 1
    if (m, q) == (2, 2):
        for ix, iy in product(range(1, 1 << len(X)), range(1, 1 << len(Y))):
            pairs = [z[x][y] for x in X for y in Y if ix >> x & 1 and iy >> y & 1]
            for subset in range(1, 1 << q):
                s = sum((-1)**((subset & c).bit_count()) for c in pairs)
                assert s*s <= len(X)*len(pairs)
                stats['rectangle_discrepancies'] += 1


def check_column(ns, j):
    # A small CRT column with two consecutive choices in each noise window.
    m = 2
    D = prod(ns)
    width = (ns[0]//2)*(D//ns[0])
    for x in range(8):
        bits = (1,)+tuple(x >> k & 1 for k in range(3))
        coeff = [t*(D//n) for t, n in zip(bits, ns)]
        def phase(v):
            return sum(a*b for a, b in zip(v, coeff)) % D
        for a1 in (0, 1, 2):
            offsets = [phase((k, a1, 1, 2)) for k in range(ns[0])]
            assert sum(t < width for t in offsets) == ns[0]//2
            stats['pivot_slices'] += 1
        for y in range(1 << m):
            mask = (1,)+tuple((y << j) >> k & 1 for k in range(3))
            parity = sum(a*b for a, b in zip(bits, mask)) % 2
            windows = [tuple(l*a*(n//2)+s for a, n, s in zip(mask, ns, noise))
                       for l in range(2) for noise in product(range(2), repeat=len(ns))]
            assert len(set(windows)) == len(windows)
            phases = [phase(v) for v in windows]
            for k in range(0, ns[0]//2, 4):
                t = k*(D//ns[0])
                if min(t, width-t)*min(ns) <= 2*len(ns)*D:
                    continue
                for h in phases:
                    count = sum((t+h-g) % D < width for g in phases)
                    assert count*(1+parity) == len(phases)
                    stats['interior_convolutions'] += 1


def main():
    for m, q in ((2, 2), (3, 4), (5, 3)):
        label_tests(m, q)
    # Two label coordinates and three distinct column groups of odd orders.
    ns = (101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157)
    moduli = (9, 5)+ns
    assert all(gcd(u, v) == 1 for i, u in enumerate(moduli) for v in moduli[:i])
    for i, j in enumerate([0, 1, 1]):
        check_column(ns[4*i:4*i+4], j)
    assert stats['interior_convolutions'] > 0
    print(json.dumps(dict(stats), sort_keys=True))


if __name__ == '__main__':
    main()
