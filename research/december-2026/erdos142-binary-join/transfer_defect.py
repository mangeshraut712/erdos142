from itertools import permutations
from math import gcd
tests=hits=0
for q in [5,7,9,11]:
 for j in [1,3]:
    H=q*j
    for t in [3,5,7]:
        if t%j:continue
        for x,y,z in permutations(range(q),3):
            if (x+z-2*y)%q:continue
            z+=2*t*q-(x+z-2*y)
            times=0
            for v in range(H):
                if gcd(v,H)>1:continue
                for c in range(H):
                    a,b,d=[w+c-((2*v+1)*w+c)%H for w in (x,y,z)]
                    assert (a+d-2*b-2*t*q) in (-H,0,H)
                    if a+d-2*b==(2*t-j)*q:times+=1
            step=x-y
            expected=sum(min(r,H-r) for v in range(H) if gcd(v,H)==1 for r in [((2*v+1)*step)%H])
            assert times==expected
            tests+=1
            hits+=times
print(tests,'defect transfers;',hits,'successful phases')
