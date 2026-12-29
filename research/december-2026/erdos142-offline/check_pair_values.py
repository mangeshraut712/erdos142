"""Exhaust the physical deletion rule on small free sources."""
from collections import Counter, defaultdict
from itertools import combinations, product


def words(row, k):
    for a, b in combinations(sorted(row), 2):
        seq = tuple(a + j * (b-a) for j in range(k))
        if all(v in row for v in seq):
            yield seq


def check(n, k, source, N):
    counts = Counter(label for x, y in product(source, repeat=2)
                     for label in [('S', x+y), ('D', x-2*y)])
    charges = defaultdict(set)
    degrees = Counter()
    total = 0
    for h in range(1, 2*n, 2):
        row = {2*x+r: x for x in source for r in (0, h) if 2*x+r < N}
        for seq in words(row, k):
            total += 1
            labels = set()
            for j in range(k-2):
                a, b, c = seq[j:j+3]
                x, y, z = row[a], row[b], row[c]
                for tag, v, site in [('S', x+z, b), ('D', x-2*y, c), ('D', z-2*y, a)]:
                    t = v-2*row[site] if tag == 'S' else v+row[site]
                    assert abs(t) == h and (site % 2 == ((t > 0) == (tag == 'S')))
                    charges[tag, v].add((h, site))
                    labels.add((tag, v))
            threshold = max(counts[label] for label in labels)
            for site in seq:
                for T in range(threshold, len(source)+1):
                    degrees[h, site, T] += 1
                    assert degrees[h, site, T] <= k*T
    assert all(len(sites) <= len(source) for sites in charges.values())
    for (tag, value), sites in charges.items():
        signed = set()
        for h, site in sites:
            t = h if (site % 2 == 1) == (tag == 'S') else -h
            signed.add(t)
        assert len(signed) == len(sites)
        assert not any(words(signed, k))
        for q in range(1, 2*n, 2):
            if len({x % q for x in source}) == len(source):
                assert sum(t % q == 0 for t in signed) <= 1
        for u in range(1, 2*n, 2):
            moduli = {abs(t)//u for t in signed if t % u == 0}
            for sign in (-1, 1):
                assert not any(words({q for q in moduli if sign*u*q in signed}, k))
    return total


if __name__ == '__main__':
    for k in range(3, 8):
        cases = total = 0
        for n in range(1, 10):
            for mask in range(1, 1 << n):
                source = {j for j in range(n) if mask >> j & 1}
                if any(words(source, k)):
                    continue
                for N in (2*n-1, 2*n):
                    cases += 1
                    total += check(n, k, source, N)
        print(k, cases, total)
