"""Finite checks of the common shift and pair multiplicity inequalities."""
from itertools import product
from collections import Counter, defaultdict
from fractions import Fraction
from math import isqrt, prod
N=360
A=[i for i in range(N) if i%7!=0]
tests=0
for direction in product((1,-1),(3,-3)):
    lines=defaultdict(list)
    for x,y in product(A,repeat=2):
        lines[x%6,direction[0]*y-direction[1]*x].append((x,y))
    law=Counter()
    for line in lines.values():
        hist=Counter()
        for x,y in line:
            for u,v in line:
                s=(u-x)*direction[0]
                assert s%6==0 and v-y==s*direction[1]
                hist[s]+=1
                tests+=1
        for s,c in hist.items():law[s]+=Fraction(c,len(line))
    assert sum(law.values())==len(A)**2
    for q in (47,53,59):
        assert sum(law[q-q0] for q0 in range(43,64))<=len(A)**2
print("shift pairs",tests)
for t in (1,3,5):
    rows=[]
    for q in range(1,60,2):
        used=set()
        for y in A:
            if y in used:continue
            for x in A:
                z=t*q+2*y-x
                if z in A and len({x,y,z})==3 and not used.intersection((x,y,z)):
                    used.update((x,y,z))
                    rows.append((x,y,z,q))
                    break
    c=Counter((y,a) for x,y,z,q in rows for a in (x,z))
    for T in (2,4,8,16):
        d=Counter(y for (y,a),b in c.items() if b>T)
        bad=sum(min(c[y,x],c[y,z])>T for x,y,z,q in rows)
        assert bad<=sum(min(30,b*b) for b in d.values())
        print(t,T,len(rows),bad)
