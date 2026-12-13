"""Eliminate the three real coefficients of the degree-two circle words exactly."""
from fractions import Fraction
from itertools import combinations, product
import json


# Slots, denominator, lower arc length, gap length; the containing arc is [0,q/3).
BLOCKS = ((11,2160,223,179), (12,240,23,19), (13,216,28,16), (14,120,16,8),
          (15,264,36,16), (16,72,10,4))


def coefficients_feasible(intervals):
    # P(j)=A+B*j+C*j*j. Eliminate A by comparing all lower/upper pairs.
    constraints = {}
    for i, j in combinations(range(len(intervals)), 2):
        li, ui = intervals[i]
        lj, uj = intervals[j]
        lower = Fraction(lj-ui,j-i)
        upper = Fraction(uj-li,j-i)
        slope = i+j
        if slope in constraints:
            old_lower, old_upper = constraints[slope]
            lower, upper = max(lower,old_lower), min(upper,old_upper)
        if lower >= upper:
            return False
        constraints[slope] = (lower,upper)
    # Now lower_v < B+v*C < upper_v. Eliminate B in the same manner.
    lower_c, upper_c = None, None
    for v, w in combinations(sorted(constraints), 2):
        lv, uv = constraints[v]
        lw, uw = constraints[w]
        low = (lw-uv)/(w-v)
        high = (uw-lv)/(w-v)
        lower_c = low if lower_c is None else max(low,lower_c)
        upper_c = high if upper_c is None else min(high,upper_c)
        if lower_c >= upper_c:
            return False
    return True


def check_block(k,q,s,g):
    counts = {}
    for sign in (0,1,-1):
        def visit(intervals, labels):
            j = len(labels)
            if j == k:
                y_offsets = [sign*((-1)**i)-2*label for i,label in enumerate(labels)]
                assert len(set(y_offsets)) == 1
                if sign:
                    assert all(label == ((sign>0) == (i%2 == 0)) for i,label in enumerate(labels))
                return 0, 1
            prefixes = leaves = 0
            alternating = sign*(q//8)*((-1)**j)
            for label,(a,b) in enumerate(((0,s),(s+g,q//3))):
                new = intervals+[(a-alternating,b-alternating)]
                if coefficients_feasible(new):
                    child_prefixes, child_leaves = visit(new, labels+[label])
                    prefixes += child_prefixes+1
                    leaves += child_leaves
            return prefixes, leaves
        prefixes, leaves = visit([],[])
        assert leaves == (2 if sign == 0 else 1)
        counts[sign] = (prefixes, leaves)
    return {"mass": str(Fraction(q//3-g,q)), "prefixes_and_words_by_sign": counts}


def check_prime_grid(k,q,s,g,prime):
    # Every quadratic modulo an odd prime has a unique Newton coefficient triple.
    allowed = {j: 4*j-prime*(q*j >= (s+g)*prime) for j in range(prime)
               if q*j < s*prime or (s+g)*prime <= q*j and 3*j < prime}
    triangular = [j*(j-1)//2 for j in range(k)]
    count = 0
    for initial, first, second in product(allowed, range(prime), range(prime)):
        values = []
        for j in range(k):
            slot = (initial+j*first+triangular[j]*second) % prime
            if slot not in allowed:
                break
            values.append(allowed[slot])
        else:
            assert all(d-3*c+3*b-a == 0 for a,b,c,d in zip(values,values[1:],values[2:],values[3:]))
            count += 1
    return count


def targeted_grid(k,q,s,g):
    prime = 100003
    tested = 0
    for word in ("low", "high", "even", "odd"):
        def high(j):
            return word == "high" or word == ("even" if j % 2 == 0 else "odd")
        # Round three initial residues of a strict interior quadratic example.
        # Its third differences before reduction are integers even on the
        # alternating sheets. Ordinary interpolation supplies the entire tuple.
        init = [int(prime*(Fraction(1,24)+Fraction(j*j,100000)+Fraction(high(j),4)))
                for j in range(3)]
        first = init[1]-init[0]
        second = init[2]-2*init[1]+init[0]
        values = []
        for j in range(k):
            slot = (init[0]+j*first+j*(j-1)//2*second) % prime
            if high(j):
                assert (s+g)*prime <= q*slot and 3*slot < prime
            else:
                assert q*slot < s*prime
            values.append(4*slot-prime*high(j))
        assert len(set(values)) >= 3
        assert all(d-3*c+3*b-a == 0 for a,b,c,d in zip(values,values[1:],values[2:],values[3:]))
        tested += 1
    return tested


def main():
    symmetric = [j*(9-j) for j in range(10)]
    assert symmetric[0] == symmetric[-1] == 0
    assert min(symmetric[1:-1]) == 8 and max(symmetric[1:-1]) == 20
    for k in range(4,11):
        labels = [int(x != 0) for x in symmetric[:k]]
        assert labels[3]-3*labels[2]+3*labels[1]-labels[0] != 0
    out = {}
    for k,q,s,g in BLOCKS:
        assert Fraction(q//3-g,q) > Fraction(1,4)
        row = check_block(k,q,s,g)
        row["retained_grid_tuples"] = [check_prime_grid(k,q,s,g,p) for p in (31,67)]
        row["targeted_nonconstant_grid_tuples"] = targeted_grid(k,q,s,g)
        out[k] = row
    print(json.dumps(out, sort_keys=True))


if __name__ == "__main__":
    main()
