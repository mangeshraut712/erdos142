#!/usr/bin/env python3
"""Finite geometry and integer checks for (D58) through (D62).

Test every progression in a few dense block layouts before imposing any
progression-free hypothesis on the copies. Separately run the actual mark
and delete operations, including prescribed classes and clipped insertions.
"""

from collections import Counter
from itertools import combinations, product
import json


def rows(n, k):
    for h in range(1, (n-1)//(k-1)+1):
        for x in range(n-(k-1)*h):
            yield tuple(x+h*j for j in range(k))


def valid_pieces(n, k, d):
    yield frozenset()
    if k == 3 or d & (d-1):
        return
    if d == 1:
        allowed = range(n)
    elif d == k-1:
        allowed = range((n+2)//3, (n+1)//2)
    else:
        allowed = range((n+3)//4)
    for p in allowed:
        yield frozenset([p])
        for q in range(1, n, 2):
            for last in range(p+q, allowed.stop, q):
                yield frozenset(range(p, last+1, q))


def geometry(counts):
    # Give the insertion piece the label -1 and type 1. All sites of
    # the mask may be present. Any later cropping only removes sites.
    for k in range(3, 10):
        for n in range(1, 25):
            for d in range(1, k):
                masks = tuple(valid_pieces(n, k, d))
                counts["masks"] += len(masks)
                for gaps in (tuple(0 for _ in range(d)),
                             tuple((i+1) % 3 for i in range(d))):
                    layout = []
                    for i, gap in enumerate(gaps):
                        layout.extend([i]*n + [None]*gap)
                    for row in rows(len(layout), k):
                        parts = tuple(layout[x] for x in row)
                        if None in parts:
                            continue
                        counts["dense_rows"] += 1
                        # No mask can affect rows starting in a later block.
                        for mask in (masks if parts[0] == 0 else masks[:1]):
                            labels = tuple(-1 if x in mask else i
                                           for x, i in zip(row, parts))
                            if min(labels) == max(labels):
                                continue
                            assert any((a-b) % 2 for a, b
                                       in zip(labels, labels[2:])), (
                                           k, n, d, gaps, row, labels)
                            counts["mixed_rows"] += 1
                if d >= 2 and len(masks) > 1 and n >= 12:
                    # The handoff to at most 12 pieces includes all rounding.
                    size = max(map(len, masks))
                    assert 12*size >= n


def is_free(S, k):
    return all(x+(k-1)*(y-x) not in S or
               not all(x+i*(y-x) in S for i in range(2, k-1))
               for x, y in combinations(sorted(S), 2))


def greedy(n, k, reverse=False):
    S = set()
    for i in (reversed(range(n)) if reverse else range(n)):
        if is_free(S | {i}, k):
            S.add(i)
    return S


def actual_marks(counts, k, n, d, base, T, mask=None):
    A, B = greedy(n, k), greedy(n, k, True)
    S = {a+b for a in A for b in B}
    source = [A if i % 2 == 0 else B for i in range(d)]
    types = [i % 2 for i in range(d)]
    if mask:
        p, u, q, L, c, e = mask
        P = [p+q*j for j in range(L)]
        Q = [u+q*j for j in range(L)]
        assert frozenset(P) in set(valid_pieces(n, k, d))
        assert Q[-1] < n
        source[0] = A.difference(P)
        source.append(B.intersection(Q))
        types.append(1)
    shifts = [i*(n+d*T)+((base-i*(n+d*T)) % d) for i in range(d)]
    pairs = [(i, j) for i, j in combinations(range(len(types)), 2)
             if types[i] != types[j]]
    trials = Counter()
    for params in product(range(T), repeat=len(types)):
        offsets = [s+d*t for s, t in zip(shifts, params)]
        assert all(s % d == base % d for s in offsets)
        assert all(y-x >= n for x, y in zip(offsets, offsets[1:]))
        pieces = source[:]
        if mask:
            t = (c-e) % d+d*params[-1]
            offsets.append(offsets[0]+p-u+q*t)
            pieces[-1] = {z for z in source[-1] if z+q*t <= Q[-1]}
            lost = source[-1]-pieces[-1]
            assert lost <= set(Q[max(0, L-t):])
            cl = (offsets[0]+p+q*c) % d
            assert {x for x in A.intersection(P) if (offsets[0]+x) % d == cl} == (
                A.intersection(P[c::d]))
            assert {x for x in pieces[-1] if (offsets[-1]+x) % d == cl} == (
                pieces[-1].intersection(Q[e::d]))
            counts["overflow_sites"] += len(lost)
        host = {}
        marked = set()
        for h, U in enumerate(pieces):
            for x in U:
                z = offsets[h]+x
                assert z not in host and 0 <= z < d*(n+d*T)
                host[z] = types[h]
                for i, j in pairs:
                    if 2*z-offsets[i]-offsets[j] in S:
                        marked.add(z)
                        trials[i, j, h, x] += 1
        for x, z in combinations(sorted(host), 2):
            y = (x+z)//2
            if (x+z) % 2 == 0 and y in host and host[x] != host[z]:
                assert y in marked
                counts["crossing_triples"] += 1
        assert is_free(set(host)-marked, k)
        counts["host_realizations"] += 1
    assert max(trials.values(), default=0) <= len(S)*T**(len(types)-1)
    counts["marked_site_tests"] += len(trials)


def averaging(counts):
    for n in range(1, 13):
        for q in range(1, n+1, 2):
            K = n//q
            # Exact multiplicity of each point for every cyclic window size.
            for L in range(1, K+1):
                freq = Counter()
                for start in range(q*K):
                    window = [(start+i*q) % (q*K) for i in range(L)]
                    freq.update(window)
                    cuts = sum(x > y for x, y in zip(window, window[1:]))
                    assert cuts <= 1
                assert freq == {x: L for x in range(q*K)}
                counts["cyclic_multiplicities"] += 1


def three_sources(counts):
    for lengths in product(range(6), repeat=3):
        for gaps in product(range(2), repeat=2):
            host = [0]*lengths[0]+[None]*gaps[0]+[1]*lengths[1]
            host += [None]*gaps[1]+[2]*lengths[2]
            for x, y, z in rows(len(host), 3):
                if None not in (host[x], host[y], host[z]):
                    if host[x] == host[z]:
                        assert host[y] == host[x]
                    else:
                        counts["three_source_triples"] += 1


def main():
    counts = Counter()
    geometry(counts)
    three_sources(counts)
    averaging(counts)
    for k in range(3, 6):
        for d in range(1, k):
            actual_marks(counts, k, 9, d, 1, 3)
    for k, n, d, T, mask in (
        (4, 10, 1, 7, (1, 0, 3, 3, 0, 0)),
        (4, 17, 2, 4, (1, 2, 3, 2, 1, 0)),
        (5, 14, 4, 3, (5, 1, 1, 2, 0, 1)),
        (6, 14, 4, 3, (0, 5, 1, 4, 3, 2)),
        (4, 3, 2, 8, (0, 0, 1, 1, 0, 0)),
    ):
        actual_marks(counts, k, n, d, 0, T, mask)
    print(json.dumps(dict(counts), sort_keys=True))


if __name__ == "__main__":
    main()
