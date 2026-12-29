"""Directed growth and paired payment checks for FE."""
from functools import lru_cache
@lru_cache(None)
def cover(rows):
    if not rows:return frozenset()
    return min((cover(tuple(e for e in rows if u not in e))|{u} for u in rows[0]),key=len)
from itertools import combinations, product
from collections import Counter
counts=Counter()
def check(A,h):
    P=set()
    O=[]
    H=[]
    for x,z in combinations(A,2):
        for y in A:
            d=x+z-2*y
            i=int(d<0)
            if abs(d)==h:
                P.add((y,1-i))
                O.append(((x,i),(z,i)))
            if abs(d)==2*h:
                H.append(((x,i),(y,1-i),(z,i)))
    O=[e for e in O if not P.intersection(e)]
    H=[e for e in H if not P.intersection(e)]
    if not H or not O:return
    counts['sources']+=1
    optimum=min(len(cover(tuple(e for e in O+H if len({t[v]^i for v,i in e})==1)))
                for t in (dict(zip(A,seq)) for seq in product((0,1),repeat=len(A))))

    counts["positive"]+=optimum>0
    for signs in product((0,1),repeat=len(O)):
        U={e[i][0] for e,i in zip(O,signs)}
        sinks=[e[1-i][0] for e,i in zip(O,signs)]
        seen=set()
        while True:
            F=set()
            arcs=[]
            V=U.copy()
            for (x,i),u,(z,_) in H:
                y=u[0]
                if y in U and z not in U:
                    V.add(z)
                    F.add((z,i))
                if y not in U and x in U and z in U:
                    V.add(y)
                    F.add(u)
                if y in U and z in U:arcs.append((y,(z,i)))
                if x in U and z in U and y in U:arcs.append((x,u))
            assert seen.isdisjoint(F)
            seen.update(F)
            Q=F
            seeds=[e[i][0] for e,i in zip(O,signs)]
            flow=min(sum(v not in S for v in seeds)+sum(v in S for v in sinks)
                     +len({u for v,u in arcs if v in S and u[0] not in S})
                     for k in range(len(U)+1) for S in map(set,combinations(U,k)))
            assert optimum<=len(F)+flow
            counts["positive_flow"]+=flow>0
            bad=[e for e in O if all(v in U for v,i in e)]
            assert len(bad)==sum(v in U for v in sinks)
            assert optimum<=len(Q)+len(bad)
            paid=P|Q|{e[0] for e in bad}
            for b in (0,1):
                X={2*v+h for v in A}|{2*v+2*h*((v in U)^b) for v in A
                    if (v,(v in U)^b) not in paid}
                assert all((x+z)%2 or (x+z)//2 not in X for x,z in combinations(X,2))
            counts["layers"]+=1
            counts["arrivals"]+=len(F)
            if V==U:break
            U=V
for h in (7,9,11):
    for tail in combinations(range(1,2*h+3),6):
        A=(0,)+tail
        if len({v%h for v in A})==7 and all((x+z)%2 or (x+z)//2 not in A for x,z in combinations(A,2)):
            check(A,h)
print(dict(counts))
