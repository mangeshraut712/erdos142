"""Certify the continuous arc classification and check the defect on finite grids."""
from fractions import Fraction
from itertools import combinations, product
import json


ARCS = ((0, 6), (10, 14))  # Circumference 18


def classify_polygons():
    # On a fixed winding word the initial point X lies between four affine
    # lower and four affine upper bounds. Their order can change only at
    # a line intersection. Include the intersections themselves to test
    # all one-sided interval conventions and the exact steps 0,4,6,9.
    cases = regions = strict_points = 0
    feasible_words = set()
    for labels in product(range(2), repeat=4):
        for tail in product(range(3), repeat=3):
            winding = (0, *tail)
            lines = [(edge + 18*winding[j], -j)
                     for j, label in enumerate(labels) for edge in ARCS[label]]
            cuts = {Fraction(x) for x in (0,4,6,9)}
            for (a,s), (b,t) in combinations(lines,2):
                if s != t:
                    cross = Fraction(b-a, s-t)
                    if 0 <= cross <= 9:
                        cuts.add(cross)
            cuts = sorted(cuts)
            probes = cuts + [(a+b)/2 for a,b in zip(cuts,cuts[1:])]
            cases += 1
            for step in probes:
                lower = max(a+s*step for a,s in lines[::2])
                upper = min(a+s*step for a,s in lines[1::2])
                if lower >= upper:
                    continue
                feasible_words.add((labels,winding))
                regions += 1
                if step in cuts:
                    strict_points += 1
                if step <= 4:
                    assert len(set(labels)) == 1
                elif step <= 6:
                    assert labels == (1,0,0,1)
                else:
                    assert labels[0] != labels[1] and labels[:2] == labels[2:]
                if labels != (1,0,0,1):
                    offsets = [18*u+9*v for u,v in zip(winding,labels)]
                    assert offsets[0]+offsets[2] == 2*offsets[1]
                    assert offsets[1]+offsets[3] == 2*offsets[2]
    assert ((1,0,0,1),(0,1,1,1)) in feasible_words
    assert any(w[0] == (0,1,0,1) for w in feasible_words)
    return {"polygons": cases, "feasible_probes": regions,
            "feasible_breakpoint_probes": strict_points, "feasible_words": len(feasible_words)}


def grid(q):
    # Folded coordinates are integers scaled by 2q; defects use scale 4q^2.
    data = {}
    for x in range(q):
        in_base = 3*x < q
        in_extra = 5*q <= 9*x < 7*q
        if in_base or in_extra:
            y = 2*x - q*int(in_extra)
            data[x] = (y, y*y + 4*q*q*int(in_extra), int(in_extra))
    return data


def check_grids():
    quartets = exceptions = antipodal = 0
    for q in (7,11,13,17,18,19,31,36,53,72,97,127):
        data = grid(q)
        for x, step in product(data, range(q)):
            slots = [(x+j*step) % q for j in range(4)]
            if any(t not in data for t in slots):
                continue
            y, f, labels = zip(*(data[t] for t in slots))
            defect = f[0]+f[3]-f[1]-f[2]
            dist = min(2*step % q, -2*step % q)
            assert defect >= 4*dist**2
            if labels == (1,0,0,1):
                assert defect > 4*q*q
                exceptions += 1
            else:
                assert y[0]+y[2] == 2*y[1] and y[1]+y[3] == 2*y[2]
            if step and 2*step % q == 0:
                assert len(set(y)) == 1 and defect == 0
                antipodal += 1
            quartets += 1
    assert exceptions > 0 and antipodal > 0
    return {"quartets": quartets, "exceptional_quartets": exceptions,
            "nonzero_order_two_quartets": antipodal}


def main():
    assert Fraction(3,10) < Fraction(5,9)**2
    print(json.dumps({"continuous": classify_polygons(), "grids": check_grids()}, sort_keys=True))


if __name__ == "__main__":
    main()
