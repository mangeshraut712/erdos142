"""Check the shared-row rule on all small signed affine lifts."""
from collections import defaultdict
from itertools import combinations
from math import gcd

def verify(k):
    # Truncate two infinite progression grids to k points each.
    # Group by the matching index triples at the first common positions.
    count = 0
    for a in range(1,(k-1)//2+1):
        for b in range(1,(k-1)//2+1):
            if gcd(a,b) != 1:
                continue
            by_shape = defaultdict(list)
            for step in (a,b):
                for h in range(1,16,2):
                    for row in (0,1):
                        for slope in range(-15,16,2):
                            # Translation normalizes the first source to zero.
                            ys = tuple((i*step*slope + (row-((row+i*step)%2))*h)//2
                                       for i in range(3))
                            by_shape[ys].append((step,h,row))
            for options in by_shape.values():
                for (d,h,r),(e,j,s) in combinations(options,2):
                    if sorted((d,e)) != sorted((a,b)):
                        continue
                    assert d%2 == e%2 == 1 and h==j and r==s
                    count += 1
    return count

if __name__ == "__main__":
    print("Checks including coincident source coordinates:",verify(20))
