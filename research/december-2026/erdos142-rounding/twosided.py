"""Two-sided physical slot cuts for FF."""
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

        V=set(sinks)&U
        seeds={e[i] for e,i in zip(O,signs)}
        targets={e[1-i] for e,i in zip(O,signs)}
        while True:
            I=U&V
            F=set()
            arcs=[]
            NU=U.copy()
            NV=V.copy()
            for X,Y,Z in H:
                x,y,z=X[0],Y[0],Z[0]
                if y in U and z not in U:NU.add(z);F.add(Z)
                if x in U and z in U and y not in U:NU.add(y);F.add(Y)
                if y in V and x in U and z in U and x not in V:NV.add(x);F.add(X)
                if (x not in U or x in V) and z in V and y in U and y not in V:NV.add(y);F.add(Y)
                if y in I and z in I and (x in V or x not in U):arcs.append((Y,Z))
                if x in I and y in I and z in U:arcs.append((X,Y))
            nodes={(v,b) for v in I for b in (0,1)}-P
            def cut(S):
                forced={u for u in seeds&nodes if u[0] not in S}|{u for u in targets&nodes if u[0] in S}
                edges=tuple((v,w) for v,w in arcs if v[0] in S and w[0] not in S and not forced.intersection((v,w)))
                return forced|cover(edges)
            cost,B,S=min(((len(B),B,S) for k in range(len(I)+1) for S in map(set,combinations(I,k))
                          for B in [cut(S)]),key=lambda v:v[0])
            assert optimum<=len(F)+cost
            paths=set()
            def walk(v,used,span,shift):
                if v in targets:
                    paths.add(used)
                    assert span+h*shift==v[0]+h*v[1]-start[0]-h*start[1]
                    return
                w=(v[0],1-v[1])
                if w in nodes-used:walk(w,used|{w},span,shift+w[1]-v[1])
                for a,b in arcs:
                    if a==v and b not in used:
                        delta=b[0]-v[0]+h*(b[1]-v[1])
                        assert delta>0
                        walk(b,used|{b},span+delta,shift)
            for start in seeds&nodes:walk(start,frozenset([start]),0,0)
            dp={frozenset():0}
            for path in paths:
                for mask,n in list(dp.items()):
                    if not mask&path:dp[mask|path]=max(dp.get(mask|path,0),n+1)
            assert max(dp.values())==cost
            counts["paths"]+=len(paths)
            choice=(U-V)|S
            for b in (0,1):
                X={2*v+h for v in A}|{2*v+2*h*((v in choice)^b) for v in A
                    if (v,(v in choice)^b) not in P|B|F}
                assert all((x+z)%2 or (x+z)//2 not in X for x,z in combinations(X,2))
            counts["layers"]+=1
            counts["positive_cut"]+=cost>0
            counts["smaller_region"]+=len(I)<len(U)
            if NV!=V:V=NV
            elif NU!=U:U=NU;V=set(sinks)&U
            else:break
for h in (7,9,11):
    for tail in combinations(range(1,2*h+3),6):
        A=(0,)+tail
        if len({v%h for v in A})==7 and all((x+z)%2 or (x+z)//2 not in A for x,z in combinations(A,2)):
            check(A,h)
print(dict(counts))
