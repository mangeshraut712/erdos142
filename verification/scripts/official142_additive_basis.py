"""Check the sumset projection and the lift of a finite additive basis."""

from itertools import combinations
import json
from math import gcd


def sumset(a, b):
    return {x+y for x in a for y in b}


def check_cyclic_growth():
    cases = lifted = 0
    for mod in range(2, 14):
        for k in range(mod):
            for extra in combinations(range(1, mod), k):
                sites = {0, *extra}
                if gcd(mod, *sites)>1:
                    continue
                double = {x%mod for x in sumset(sites, sites)}
                assert len(double)==mod or 2*len(double)>=3*len(sites)
                cases += 1
                if mod>9:
                    continue
                base = sites|{mod}
                level = {0}
                t=0
                while len({x%mod for x in level})<mod:
                    level=sumset(level,base)
                    t+=1
                for u in range(t+1, 2*t+4):
                    level=sumset(level,base)
                    assert all(x in level for x in range(t*mod,(u-t)*mod+1))
                lifted+=1
    return cases,lifted


def check_projections():
    # Finite-grid analogues of the random projections use modulus s*p so
    # all defect shifts with gcd(d,s*p)=1 are uniform modulo s*p.
    checks = deleted = 0
    for sites, k in (([0,1,3,4],3), ([0,2,3,5],3), ([0,1,2,4,7],4)):
        label = set(sites)
        assert all(not all(a+j*d in label for j in range(k))
                       for a in sites for d in range(1,max(sites)+1))
        for bins,grid in ((7,77),(11,143)):
            for theta in range(grid):
                for shift in range(0, grid, 7):
                    positions = {a: (a*theta+shift)%grid for a in sites}
                    bin_size=grid//bins
                    mapping = {a:p//bin_size for a,p in positions.items()}
                    reps = {}
                    for a in sites:
                        reps[mapping[a]] = a
                    for rule in ("sum", "endpoint"):
                        bad=set()
                        for x,y,z in combinations(sorted(reps),3):
                            if x+z != 2*y:
                                continue
                            a,b,c=(reps[v] for v in (x,y,z))
                            d=a+c-2*b
                            if d==0:
                                continue
                            t=positions[b if rule=="sum" else a]%bin_size
                            lo=(-2*t if rule=="sum" else t-2*bin_size)
                            width=(2 if rule=="sum" else 3)*bin_size
                            assert (d*theta-lo)%grid < width
                            bad.add(y if rule=="sum" else x)
                        kept=set(reps)-bad
                        assert not any(all(x+j*d in kept for j in range(k))
                                       for x in kept for d in range(1,bins))
                        checks+=1
                        deleted+=bool(bad)
    assert deleted
    return checks,deleted


def check_mark_probabilities():
    # On this finer grid each nonzero increment below 17 acts invertibly.
    # The common translation makes the anchor's remainder independent.
    bins, width = 17, 19
    period = bins*width
    counts = 0
    for d in range(1,17):
        assert gcd(d,period)==1
        for t in range(width):
            middle = sum((d*z+2*t)%period < 2*width for z in range(period))
            end = sum((d*z-t+2*width)%period < 3*width for z in range(period))
            assert (middle,end)==(2*width,3*width)
            counts+=2
    return counts


if __name__ == "__main__":
    cyclic,lifts=check_cyclic_growth()
    projections,marked=check_projections()
    print(json.dumps({"cyclic_growth_cases":cyclic,"interval_lifts":lifts,
                      "projection_rules":projections,"marked_projections":marked,
                      "conditional_mark_probabilities":check_mark_probabilities()},
                     sort_keys=True))
