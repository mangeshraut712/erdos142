"""Exact phase averages for a modular shear with nonnegative real drift."""
from fractions import Fraction as F
from itertools import combinations,product
from math import gcd
def norm(x):
    return min(x%1,(-x)%1)
def check(A,h,t,b):
    assert gcd(2-2*t,h)==1
    slope=F(2*t,h)+b
    den=slope.denominator
    rows={(x,y,z) for x,z in combinations(A,2) for y in A if abs(x+z-2*y)==h}
    counts=dict.fromkeys(rows,0)
    for k in range(den):
        Y={(2-2*t)*x+h*(int((slope*x+F(k,den))//1)+1+i):x for x in A for i in (0,1)}
        assert len(Y)==2*len(A) and min(Y)>=0
        seen=set()
        for l,m,r in combinations(sorted(Y),3):
            if l+r==2*m:
                x,y,z=Y[l],Y[m],Y[r]
                seen.add((min(x,z),y,max(x,z)))
        assert seen<=rows
        for row in seen:counts[row]+=1
    for (x,y,z),c in counts.items():
        assert F(c,den)==1-b*h/2-norm(slope*(z-x)/2)
    return den,len(rows)
cases=lifts=rows=0
for h,p in [(9,3),(25,5),(45,3),(49,7)]:
    for A in [(0,1,h+2,2*h+4),(0,p,h+2*p,2*h+1),(1,4,h+7,2*h+8),(0,1,2*h+2,3*h+4)]:
        if len({v%h for v in A})<4 or any(x+z==2*y for x,y,z in combinations(sorted(A),3)):continue
        for r,j in product(range(p),range(4)):
            a,b=check(A,h,r*h//p,F(j,3*h))
            cases+=1
            lifts+=a
            rows+=b
print(cases,lifts,rows)
for p in [3,5,7,11,13,17,19,23]:
    for d in range(p):
        for l in range(113):
            x=F(l,113)
            avg=sum(1-4*norm(x+F(r*d,p)) for r in range(p))/p
            assert avg==(1-4*norm(x) if not d else (1-4*norm(p*x))/p**2)
    print(p,p*113)
