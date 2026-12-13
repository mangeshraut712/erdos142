"""Certify rectification of the two-arc blocks by exact rational inequalities."""
from fractions import Fraction
from math import lcm
import json


# k, circle circumference, first arc length, intervening gap, second arc length
BLOCKS = ((5,12,4,2,3), (6,15,5,2,4), (7,28,9,3,9),
          (8,48,16,5,15), (9,12,4,1,4))


def continuous_block(k, q, first, gap, second):
    arcs = ((0,first), (first+gap,first+gap+second))
    counts = {"feasible_prefixes": 0, "feasible_full_words": 0}

    def extend(intervals, offsets, left, right):
        j = len(intervals)
        if j == k:
            assert all(a+c == 2*b for a,b,c in zip(offsets,offsets[1:],offsets[2:]))
            counts["feasible_full_words"] += 1
            return
        for label, (start,end) in enumerate(arcs):
            for wind in range((j+1)//2+1):
                low, high = q*wind+start, q*wind+end
                lower, upper = left, right
                for i, (old_low,old_high) in enumerate(intervals):
                    lower = max(lower, Fraction(low-old_high,j-i))
                    upper = min(upper, Fraction(high-old_low,j-i))
                if lower < upper:
                    counts["feasible_prefixes"] += 1
                    extend(intervals+[(low,high)], offsets+[2*wind+label], lower, upper)

    extend([], [], Fraction(0), Fraction(q,2))
    assert counts["feasible_full_words"] >= 4
    return {"mass": str(Fraction(first+second,q)), **counts}


def check_secondary_grids(k, degree, prime):
    multiplier = lcm(*range(1,degree+1))
    delta = Fraction(1,degree+1)
    span = min(s*((k-1)//s) for s in range(1,degree+1))
    width = multiplier*(1-delta)/span
    assert 0 < width < 1
    good = 0
    nonconstant = 0
    for b in (Fraction(0), Fraction(1,7), Fraction(2,5)):
        folded = {}
        for j in range(prime):
            x = Fraction(j, prime)
            y = (multiplier*x+b) % 1
            if x < 1-delta and y < 1-width:
                folded[j] = y
        for x in folded:
            for h in range(prime):
                slots = [(x+j*h) % prime for j in range(k)]
                if all(t in folded for t in slots):
                    values = [folded[t] for t in slots]
                    assert all(a+c == 2*b for a,b,c in zip(values, values[1:], values[2:]))
                    good += 1
                    nonconstant += int(h != 0)
    return {"tuples": good, "nonconstant": nonconstant}


def main():
    blocks = {k: continuous_block(k,q,a,g,b) for k,q,a,g,b in BLOCKS}
    grids = {f"k{k}_Q{q}_p{p}": check_secondary_grids(k,q,p)
             for k,q,p in ((11,2,97),(21,3,157),(43,4,257))}
    assert all(row["nonconstant"] for row in grids.values())
    multiplier = 1
    for q in range(1,1001):
        multiplier = lcm(multiplier,q)
        assert multiplier <= 4**q
    print(json.dumps({"arc_blocks": blocks, "secondary_grids": grids}, sort_keys=True))


if __name__ == "__main__":
    main()
