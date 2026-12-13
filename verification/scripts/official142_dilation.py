#!/usr/bin/env python3
"""Integer checks for the dilation replacement, (D63) through (D65)."""

from collections import Counter
from itertools import product
import json


def progression_masks(n, k):
    return [sum(1 << (i+j*h) for j in range(k))
            for h in range(1, (n-1)//(k-1)+1)
            for i in range(n-(k-1)*h)]


def is_free(mask, rows):
    return all(mask & row != row for row in rows)


def sites(mask, n):
    return [i for i in range(n) if mask & (1 << i)]


def check_pairs(counts):
    for k in (4, 5):
        for n in range(2, 7):
            rows = progression_masks(n, k)
            free = [mask for mask in range(1, 1 << n) if is_free(mask, rows)]
            m = max(mask.bit_count() for mask in free)
            # Keep every ordered pair of maximizers for this check.
            examples = [sites(mask, n) for mask in free if mask.bit_count() == m]
            for A, B in product(examples, repeat=2):
                double_sum = {2*(a+b) for a in A for b in B}
                counts["pairs"] += 1
                for d in range(1, n+1):
                    for e in range(2*d):
                        original = {b for b in B if (b-e) % (2*d)}
                        W = [t for t in range(-1, 3*n) if (t-e) % 2 == 0]
                        inserted_total = deleted_total = 0
                        for t in W:
                            insert = {t-2*a for a in A if 0 <= t-2*a < n
                                      and (t-2*a-e) % (2*d) == 0}
                            assert not original & insert
                            host = original | insert
                            mark = {z for z in host if z+t in double_sum}
                            occupied = sum(1 << z for z in host)
                            if not is_free(occupied, rows):
                                counts["illegal_before_deletion"] += 1
                            assert is_free(sum(1 << z for z in host-mark), rows)
                            inserted_total += len(insert)
                            deleted_total += len(mark)
                            counts["offsets"] += 1
                        assert deleted_total <= 2*m*len(double_sum)
                        assert inserted_total-2*m*len(double_sum) <= (
                            (m-len(original))*len(W))


def check_dense_rows(counts):
    # Each mixed row has an old internal site with a new neighbor.
    # Its opposite neighbor must be deleted, regardless of the source sets.
    for k in range(4, 12):
        for d in range(1, 16):
            for start, step in product(range(2*d), repeat=2):
                word = [(start+i*step) % (2*d) == 0 for i in range(k)]
                if any(word) and not all(word):
                    witnesses = [i for i in range(1, k-1)
                                 if not word[i] and (word[i-1] or word[i+1])]
                    assert witnesses
                    counts["mixed_patterns"] += 1
    # The geometry fails at k = 3. The mark test leaves all three sites.
    A, B, t = {0}, {0, 2}, 1
    raw = B | {t-2*a for a in A}
    assert raw == {0, 1, 2}
    assert not {z+t for z in raw} & {2*(a+b) for a in A for b in B}


def check_rounding(counts):
    for n in range(2, 26):
        for d in range(1, n+3):
            for e in range(2*d):
                W = [t for t in range(n-1, 2*n-1) if (t-e) % 2 == 0]
                assert 3*len(W) >= n
                windows = [{a for a in range(n) if 0 <= t-2*a < n}
                           for t in W]
                assert all(abs(2*len(I)-n) <= 1 for I in windows)
                for a in range(n):
                    valid = [t for t in W if 0 <= t-2*a < n]
                    hits = sum((t-2*a-e) % (2*d) == 0 for t in valid)
                    assert d*(hits+1) >= len(valid)
                    counts["averaged_site_tests"] += 1

            # Vary the desired offset residue by varying lambda directly.
            # The resulting target e runs over all classes modulo 2d.
            for length in {n//2, (n+1)//2}:
                for x in range(n-length+1):
                    t0 = 2*x+n-1
                    for T in (1, 2, 4):
                        for shift in (0, 2*d-1, 2*d*T-1):
                            t = t0+shift
                            for a in range(x, x+length):
                                assert 0 <= t0-2*a < n
                                if t-2*a >= n:
                                    assert a < x+d*T
                                    counts["clipped_sites"] += 1
                            counts["half_windows"] += 1


def main():
    counts = Counter()
    check_pairs(counts)
    check_dense_rows(counts)
    check_rounding(counts)
    print(json.dumps(dict(counts), sort_keys=True))


if __name__ == "__main__":
    main()
