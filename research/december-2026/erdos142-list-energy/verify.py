"""Finite checks for distinct completions, correlation and rough moduli."""
from itertools import combinations, product
from collections import Counter
def energy(S):
    return sum(v*v for v in Counter(x-y for x,y in product(S,repeat=2)).values())
def free(A):
    return all(x+z!=2*y for x,y,z in combinations(A,3))
tests=0
for n in range(4,13):
    A=max((a for t in range(1,n+1) for a in combinations(range(n),t) if free(a)),key=len)
    pairs=list(combinations(A,2))
    EA=energy(A)
    for a,b,c in [(1,1,2),(2,-1,1),(-1,2,1)]:
        P={a*x+b*y for x,y in pairs}
        counts=Counter(c*z-r for z,r in product(A,P))
        assert sum(i*i for i in counts.values())**2<=EA*len(P)**3
        for h in range(1,2*n,2):
            for sign in [-1,1]:
                cand=[(x,y,z) for x,y in pairs for z in A if c*z-a*x-b*y==sign*h and z not in (x,y)]
                for t in range(1,min(len(A)//3,len(cand))+1):
                    for F in combinations(cand,t):
                        if len(set().union(*map(set,F)))==3*t:
                            assert len({a*x+b*y for x,y,z in F})==t<=counts[sign*h]
                            tests+=1
print('disjoint triple subfamilies',tests)
from math import gcd
for m in [3,7,13,31]:
    moduli=[q for q in range(500,1000) if all(gcd(q,t)==1 for t in range(2,2*m+1))]
    H={q*u for q in moduli for u in range(1,2*m,2)}
    assert len(H)==m*len(moduli)
    print(m,len(moduli),len(H))
