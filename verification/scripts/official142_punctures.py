#!/usr/bin/env python3
"""Exact finite checks for one-class replacement and puncture extraction."""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations
from math import comb
import json


@lru_cache(None)
def rows(k, length):
    return tuple(tuple(a+j*d for j in range(k))
                 for d in range(1, (length-1)//(k-1)+1)
                 for a in range(length-(k-1)*d))


@lru_cache(None)
def maximum(k, length):
    masks = [sum(1 << x for x in row) for row in rows(k, length)]
    for size in range(length, -1, -1):
        for a in combinations(range(length), size):
            mask = sum(1 << x for x in a)
            if all(mask & pattern != pattern for pattern in masks):
                return frozenset(a)
    raise AssertionError("the empty set is admissible")


def check_model(k, p, M, C, counts):
    n = M//p
    R = len(maximum(k, M))
    delta = R-len(C)
    A = maximum(k, n)
    m = len(A)
    all_rows = rows(k, M)
    punctures = {}
    holes = [set() for _ in range(p)]
    witnesses = defaultdict(set)
    for row in all_rows:
        outside = [x for x in row if x not in C]
        assert outside
        if len(outside) != 1 or (row[1]-row[0]) % p == 0:
            continue
        hole, = outside
        h = row.index(hole)
        holes[hole % p].add(hole)
        old = tuple(x for x in row if x != hole)
        for pair in combinations(old, 2):
            witnesses[pair].add(hole)
        ell = k//2+int(k % 4 == 3)
        source = max((row[:h], row[h+1:]), key=len)[:ell]
        if len(source) < ell:
            assert k % 4 == 3 and h == k//2 and h % 2
            source = row[::2]
            counts["central_step_doublings"] += 1
        assert len(source) == ell and set(source) <= C
        d = source[1]-source[0]
        assert d % p and all(y-x == d for x, y in zip(source, source[1:]))
        punctures[row] = hole, old, source
        counts["puncture_certificates"] += 1
    assert all(len(hs) <= k**3 for hs in witnesses.values())
    H = sum(map(len, holes))
    for T in range(1, n+1):
        loss = len(maximum(k, T-1))
        assert T*(p*m-R-(p-1)*delta-p*loss) <= m*H
        counts["averaged_bounds"] += 1

    for i in range(p):
        kept = {x for x in C if x % p != i}
        ci = len(C)-len(kept)
        charges = Counter()
        candidates = []
        for t in range(-n, n+1):
            inserted = {p*(x+t)+i for x in A if 0 <= x+t < n}
            assert len(inserted) >= m-len(maximum(k, abs(t)))
            union = kept | inserted
            used = set()
            selected = []
            for row in all_rows:
                if not all(x in union for x in row):
                    continue
                hole, old, _ = punctures[row]
                assert set(row) & inserted == {hole} and hole in holes[i]
                assert len({x % p for x in row}) == k
                if k == 3:
                    z = hole//p-t
                    assert z in A
                    if row[1] == hole:
                        x, j = divmod(row[0], p)
                        y, l = divmod(row[2], p)
                        carry = p*(x+y-2*z-2*t)
                        assert carry == 2*i-j-l
                        counts["inserted_midpoints"] += 1
                    else:
                        x, j = divmod(row[2] if hole == row[0] else row[0], p)
                        y, l = divmod(row[1], p)
                        carry = p*(x+z-2*y+t)
                        assert carry == 2*l-j-i
                        counts["inserted_endpoints"] += 1
                    assert carry in (-p, 0, p)
                if used.isdisjoint(row):
                    selected.append(row)
                    used.update(row)
            assert len(union-used) <= R and k*len(selected) == len(used)
            assert len(union-holes[i]) <= R
            counts["insertion_trials"] += 1
            if 0 <= t < n:
                candidates.append(selected)
                charges.update(inserted & holes[i])
                T = t+1
                assert max(charges.values(), default=0) <= m
                assert T*(m-ci-delta-len(maximum(k, t))) <= sum(charges.values())
                assert sum(charges.values()) <= m*len(holes[i])
                counts["residue_bounds"] += 1

        # Use the actual finite costs to test the greedy exclusions even
        # on examples too small for the asymptotic number of lists.
        forbidden, used_holes, old_pairs, projected = set(), set(), set(), set()
        rounds = 0
        while True:
            available = [[row for row in selection
                          if punctures[row][0] not in forbidden]
                         for selection in candidates]
            lost = sum(map(len, candidates))-sum(map(len, available))
            assert lost <= m*len(forbidden)
            assert len(forbidden) <= rounds*m*(1+k**3*comb(k-1, 2))
            best = max(available, key=len)
            if not best:
                break
            for row in best:
                hole, old, source = punctures[row]
                assert hole not in used_holes
                used_holes.add(hole)
                assert source not in projected
                projected.add(source)
                forbidden.add(hole)
                for pair in combinations(old, 2):
                    assert pair not in old_pairs
                    old_pairs.add(pair)
                    forbidden.update(witnesses[pair])
            rounds += 1
        counts["greedy_rounds"] += rounds
        if rounds > 1:
            counts["multiple_round_examples"] += 1
    counts["models"] += 1


def main():
    counts = Counter()
    for k in range(3, 8):
        for p in (3, 5, 7):
            if p < k:
                continue
            for M in range(p, 11):
                for bits in range(1 << M):
                    C = frozenset(x for x in range(M) if bits >> x & 1)
                    if any(C.issuperset(row) for row in rows(k, M)):
                        continue
                    check_model(k, p, M, C, counts)
            for M in (2*p+1, 3*p):
                C = maximum(k, M)
                check_model(k, p, M, C, counts)
                check_model(k, p, M, C-{min(C)}, counts)
    for k in range(3, 101):
        assert 1+k**3*comb(k-1, 2) <= k**5
        for h in range(k):
            ell = k//2+int(k % 4 == 3)
            if max(h, k-1-h) < ell:
                assert k % 4 == 3 and h == k//2 and h % 2
    assert counts["multiple_round_examples"] > 0
    assert counts["central_step_doublings"] > 0
    assert counts["inserted_endpoints"] and counts["inserted_midpoints"]
    print(json.dumps({"status": "ok", **counts}, sort_keys=True))


if __name__ == "__main__":
    main()
