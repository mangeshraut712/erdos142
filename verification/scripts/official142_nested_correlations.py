#!/usr/bin/env python3
"""Finite checks of (S66) and (S68). The limit law requires the analytic proof."""
from collections import Counter
from itertools import combinations
from fractions import Fraction as F
import json


def check_table(a, count):
    # Levels h,i,j,k have indices 0,1,2,3. A bit of s chooses
    # one of the two branches at the corresponding higher level.
    x = [tuple((a >> (offset + (s >> i))) & 1 for s in range(8))
         for i, offset in enumerate((0, 8, 12, 14))]
    for low, high in combinations(range(4), 2):
        flip = 1 << (high-1)
        if any(x[low][s] and x[high][s] and x[low][s ^ flip] for s in range(8)):
            return
    count['admissible'] += 1
    for low, mid, high in combinations(range(4), 3):
        codes = [x[low][s]+2*x[low][s ^ (1 << (mid-1))]+4*x[mid][s]
                 for s in range(8)]
        assert max(codes) <= 6
        for s in range(8):
            if codes[s] in (3,4) and codes[s ^ (1 << (high-1))] in (1,2,5,6):
                return
    count['after_zero_cells'] += 1
    for start in (0,1):
        total = 0
        for s in (start, start ^ 2, start ^ 4, start ^ 6):
            def code(t):
                return x[0][t]+2*x[0][t ^ 1]+4*x[1][t]
            u,v,y = code(s), code(s ^ 4), code(s ^ 6)
            a0,k,l = x[1][s], x[2][s], x[2][s ^ 4]
            d = int(u in (1,2) and v in (1,2))-int({u,v}=={5,6})
            value = k*l*d-k*int({v,y}=={5,6})+(a0-k)*l*int({v,y}=={1,2})
            total += value
            if value < 0:
                count['negative_summands'] += 1
        assert total >= 0
        count['four_point_sums'] += 1
        if total == 0:
            count['zero_sums'] += 1


def main():
    count = Counter()
    for a in range(1 << 15):
        check_table(a, count)
        count['tables'] += 1
    assert count['admissible'] == 6991
    assert count['after_zero_cells'] == 1387 and count['negative_summands'] > 0
    # Complementary codes have identical rows. The law with forced
    # a=c=1/54 and e=0 has the conditional means in the proof.
    def cell(u,v):
        if 0 in (u,v):
            return F(1,9) if u == v else F(1,27)
        if u in (3,4) or v in (3,4):
            return F(1,27) if u in (3,4) and v in (3,4) else F(0)
        return F(1,54)
    assert sum(cell(u,v) for u in range(7) for v in range(7)) == 1
    for v in range(7):
        p = sum(cell(u,v) for u in range(7))
        assert p == (F(1,3) if not v else F(1,9))
        for mask in (1,2,4):
            assert sum(cell(u,v) for u in range(7) if u & mask) == p/3
        assert sum(cell(u,v) for u in (3,5,6)) == p/3
        count['conditional_code_laws'] += 1
    d = sum(cell(u,v) for u in (1,2) for v in (1,2)) - 2*cell(5,6)
    assert d == F(1,27)
    assert d/6-2*cell(5,6)/3 == -F(1,162)
    print(json.dumps(dict(count), sort_keys=True))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    main()
