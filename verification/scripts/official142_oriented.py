#!/usr/bin/env python3
"""Integer checks for the two directional replacements and their block forms."""

from collections import Counter
from itertools import combinations, product
import json


def triples(S):
    for x, z in combinations(sorted(S), 2):
        if (x+z) % 2 == 0 and (x+z)//2 in S:
            yield x, (x+z)//2, z


def free_sets(n):
    rows = [sum(1 << i for i in Q) for Q in triples(range(n))]
    for bits in range(1, 1 << n):
        if not any(bits & row == row for row in rows):
            yield {i for i in range(n) if bits & (1 << i)}


def verify_host(raw, marks, counts, key):
    if next(triples(raw), None):
        counts[key+"_illegal"] += 1
    assert not next(triples(raw-marks), None)
    counts[key] += 1


def blocks(n, A, B, T, full, counts):
    H = {a+b for a in A for b in B}
    J = {2*b-a for a in A for b in B}
    if full:
        cases = [(n, n, A, A)]
    else:
        cases = []
        for y in range(n+1):
            totals = []
            for start in range(n):
                L = min(n-start, y)
                R = y-L
                left = {a-start for a in A if start <= a < start+L}
                right = {a for a in A if a < R}
                totals.append(len(left)+len(right))
                if n*totals[-1] >= y*len(A):
                    cases.append((L, R, left, right))
            assert sum(totals) == y*len(A)
    for L, R, left, right in cases:
        H0, J0 = [{a+b for a in arm for b in B} for arm in [left, right]], [
            {2*b-a for a in arm for b in B} for arm in [left, right]]
        assert all(len(V) <= len(H) for V in H0)
        assert all(len(V) <= len(J) for V in J0)
        gap, last = (0, 0) if full else (L, R)
        deleted = 0
        for s, t, u in product(range(T), repeat=3):
            p = s
            q = L+gap+T+t
            r = L+gap+n+last+2*T+u
            raw = {a+p for a in left} | {b+q for b in B} | {a+r for a in right}
            assert len(raw) == len(left)+len(B)+len(right)
            assert max(raw) < L+gap+n+last+R+3*T
            marks = {z for z in raw if z+p-2*q in J0[0] or z+r-2*q in J0[1]}
            if full:
                marks |= {z for z in raw if 2*z-p-q in H0[0] or 2*z-r-q in H0[1]}
            deleted += len(marks)
            verify_host(raw, marks, counts, "full_blocks" if full else "arms")
        assert deleted <= T**2*2*(2*len(A)+len(B))*(len(J)+full*len(H))


def overlaps(n, A, B, T, counts):
    for s in (-3, -2, -1, 1, 2, 3):
        d = abs(s)
        pieces = [{x for x in B if i*n//d <= x < (i+1)*n//d} for i in range(d)]
        C = {s*x for x in max(pieces, key=len)}
        C = {x-min(C) for x in C}
        assert d*len(C) >= len(B) and max(C) < n
        H = {2*a-c for a in A for c in C}
        J = {2*c-a for a in A for c in C}
        assert len(H) <= len({2*a-s*b for a in A for b in B})
        assert len(J) <= len({2*s*b-a for a in A for b in B})
        cost = 0
        for t in range(T):
            D = {c+t for c in C}
            marks = {z for z in A | D if z+t in H or z-2*t in J}
            assert A & D <= marks
            cost += len(A & marks)+len(D & marks)
            verify_host(A | D, marks, counts, "overlaps")
        assert cost <= (len(A)+len(C))*(len(H)+len(J))


def ladders(n, q, L):
    return [tuple(x+i*q for i in range(L)) for x in range(n-(L-1)*q)]


def masks(n, A, B, counts):
    H = {a+b for a in A for b in B}
    J = {2*b-a for a in A for b in B}
    for q in range(1, n+1, 2):
        for L in range(1, (n-1)//q+2):
            same = ladders(n, q, L)
            double = ladders(n, 2*q, L)
            assert ladders(n, 2*q, (L+1)//2)
            for back in (False, True):
                for target, donor in product(same, double if back else same):
                    original, source = (B, A) if back else (A, B)
                    outside = original-set(target)
                    present = [j for j, x in enumerate(donor) if x in source]
                    if back:
                        present = [L-1-j for j in present]
                    deleted = 0
                    for t in range(L+1):
                        inside = {target[j+t] for j in present if j+t < L}
                        if back:
                            w = donor[-1]+2*target[0]+2*q*t
                            assert inside == {(w-x)//2 for x in donor if x in A
                                              and (w-x)//2 in target}
                            marks = {z for z in inside | outside if 4*z-w in J or w-z in H}
                        else:
                            v = target[0]-donor[0]+q*t
                            assert inside == {x+v for x in donor if x in B and x+v in target}
                            marks = {z for z in inside | outside if 2*z-v in H or z-2*v in J}
                        deleted += len(marks)
                        verify_host(inside | outside, marks, counts,
                                    "compressed" if back else "translated")
                    assert deleted <= (len(A)+len(B))*(len(H)+len(J))


def geometry(counts):
    # Check the exclusion of the unmarked orientation without sparsity.
    for n in range(1, 31):
        for L in range(n+1):
            R = n-L
            left = set(range(L))
            center = set(range(2*L, 2*L+n))
            right = set(range(2*L+n+R, 3*n))
            for x, y, z in triples(left | center | right):
                if x in left and z not in left or x not in right and z in right:
                    assert y in center
                    counts["crossing_geometry"] += 1
        for q in range(1, n+1, 2):
            K = n//q
            for L in range(1, K+1):
                freq = Counter()
                for x in range(q*K):
                    W = [(x+i*q) % (q*K) for i in range(L)]
                    assert sum(a > b for a, b in zip(W, W[1:])) <= 1
                    freq.update(W)
                assert freq == {x: L for x in range(q*K)}
                counts["cyclic_averages"] += 1


def main():
    counts = Counter()
    geometry(counts)
    for n in range(1, 7):
        pool = list(free_sets(n))
        m = max(map(len, pool))
        best = [A for A in pool if len(A) == m]
        for A, B in product(best, repeat=2):
            blocks(n, A, B, 2, False, counts)
            blocks(n, A, B, 3, True, counts)
            masks(n, A, B, counts)
            counts["maximizer_pairs"] += 1
        for A, B in product(pool, repeat=2):
            overlaps(n, A, B, 7, counts)
            counts["free_pairs"] += 1
    print(json.dumps(counts, sort_keys=True))


if __name__ == "__main__":
    main()
