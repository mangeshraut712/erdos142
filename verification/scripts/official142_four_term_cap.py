"""Verify both finite defect obstructions for every large subset of Z/9."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
import json


def quartet(x, h):
    return tuple((x+j*h) % 9 for j in range(4))


def check_zero_sum(words, sites):
    endpoints = Counter()
    middles = Counter()
    for word in words:
        assert set(word) <= sites
        h = (word[1]-word[0]) % 9
        assert h and word == quartet(word[0], h)
        endpoints.update((word[0], word[3]))
        middles.update((word[1], word[2]))
    assert endpoints == middles


def main():
    residues = set(range(9))
    reference = {0,1,2,3,5,7}
    reference_words = [quartet(0,1), quartet(1,2), quartet(5,2)]
    check_zero_sum(reference_words, reference)
    counts = {"order_three_coset": 0, "affine_six_point_set": 0}
    for size in range(6, 10):
        for selection in combinations(range(9), size):
            sites = set(selection)
            coset = next(({a,a+3,a+6} for a in range(3) if {a,a+3,a+6} <= sites), None)
            if coset is not None:
                check_zero_sum([quartet(a,3) for a in coset], sites)
                counts["order_three_coset"] += 1
                continue
            missing = residues - sites
            assert len(missing) == 3 and sum(missing) % 3 == 0
            middle, = [a for a in missing if a % 3 == (sum(missing)//3) % 3]
            ends = sorted(missing - {middle})
            assert 2*middle % 9 == sum(ends) % 9
            # Map the reference missing points (4,6,8) to this progression.
            multiplier = (middle-ends[0])*pow(2,-1,9) % 9
            shift = (ends[0] - 4*multiplier) % 9
            assert multiplier % 3 and {(multiplier*x+shift) % 9 for x in reference} == sites
            words = [tuple((multiplier*x+shift) % 9 for x in w) for w in reference_words]
            check_zero_sum(words, sites)
            counts["affine_six_point_set"] += 1

    attained = {0,1,2,5,6}
    potential = {x: (Fraction(x,9)-int(x>=5)*Fraction(1,2))**2+int(x>=5)
                 for x in attained}
    tested = 0
    for x in attained:
        for h in range(1,9):
            w = quartet(x,h)
            if set(w) <= attained:
                assert potential[w[0]]+potential[w[3]] > potential[w[1]]+potential[w[2]]
                tested += 1
    assert counts == {"order_three_coset": 103, "affine_six_point_set": 27}
    print(json.dumps({**counts, "attaining_mask_size": len(attained),
                      "attaining_mask_quartets": tested}, sort_keys=True))


if __name__ == "__main__":
    main()
