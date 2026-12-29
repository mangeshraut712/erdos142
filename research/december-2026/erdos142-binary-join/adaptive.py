from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import sqrt
n=37
# A disjoint list at each signed-absolute defect. The exchange lemma
# itself needs no freeness hypothesis.
P={}
for q in range(1,19,2):
    used=set()
    for y in range(n):
        for x,z in combinations(range(n),2):
            if len({x,y,z})==3 and abs(x+z-2*y)==q and not used.intersection((x,y,z)):
                P[q,x,y,z]=1
                used.update((x,y,z))
J=len({r[0] for r in P})
P={r:F(1,len(P)) for r in P}
for i in range(3):
    pairs=defaultdict(F); site=defaultdict(F)
    for (q,x,y,z),w in P.items():
        for u in x,y,z:site[q,u]+=w
        for u in x,z:pairs[y,u]+=w
    U=max(site.values()); B=max(P.values())
    T=16*sqrt(J*U*B)
    groups=defaultdict(list)
    for (q,x,y,z),w in P.items():
        if pairs[y,z]>pairs[y,x]:x,z=z,x
        if pairs[y,z]<=T:groups[2*y-z].append((q,x,y,z,w))
    out=defaultdict(F)
    for a,G in groups.items():
        mass=sum(r[-1] for r in G)
        if mass<F(1,24*n):continue
        for q,x,_,__,w in G:
            for _,__,y,z,v in G:
                if len({x,y,z})==3:
                    assert abs(x+z-2*y)==q
                    out[q,x,y,z]+=w*v/mass
    assert max(out.values())<=24*n*float(U)*T
    def loads(rows,local):
        L=defaultdict(F)
        for (q,x,y,z),w in rows.items():
            for u in (x,y,z): L[q if local else 0,u]+=w
        return L
    old=loads(P,False)
    assert all(w<=old[key] for key,w in loads(out,False).items())
    assert max(loads(out,True).values())<=U*(1+48*n*max(old.values()))
    assert sum(out.values())<=sum(P.values())
    print(i+1,len(out),round(float(sum(out.values())),6))
    P=out
