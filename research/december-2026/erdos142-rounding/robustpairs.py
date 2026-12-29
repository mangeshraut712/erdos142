"""Robust paths for FI."""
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


    if not optimum:return
    counts["positive"]+=1
    nodes={(v,i) for v in A for i in (0,1)}-P
    if len(set(sum(O,())))!=2*len(O):return
    terminals=set(sum(O,()))
    plans=[]
    for seq in product((0,1),repeat=len(A)-1):
        t=dict(zip(A,(0,)+seq))
        R=tuple(e for e in H if t[e[0][0]]==t[e[2][0]]!=t[e[1][0]])
        U=[e for e in O if t[e[0][0]]==t[e[1][0]]]
        if len(U)>optimum or len(cover(R))>optimum:continue
        for choices in product(*R):
            B=frozenset(choices)
            if len(B)>optimum:continue
            free=tuple(e for e in U if not B.intersection(e))
            if len(B)+len(free)==optimum:
                plans.append((t,B,free,len(B&terminals)+len(free)))
    best=min(v for t,B,free,v in plans)
    bills={B|frozenset(sel) for _,B,U,_ in plans for sel in product(*U)}
    for t,B,free,v in plans:
        if not free:continue
        counts["plans"]+=1
        for sel in product(*[(None,)+e for e in free]):
            S=[e for e,u in zip(free,sel) if u is None]
            if not S:continue
            paid=set(sel)-{None}
            W=nodes-B-paid
            for q in [None]+sorted(W):
                live=W-{q}
                pairs=[e for e in S if set(e)<=live]
                edges=[((x,0),(x,1)) for x in A if (x,0) in live and (x,1) in live]
                edges.extend(e for e in O if set(e)<=live and e not in S)
                opts=[[(y,a) for a in (x,z) if t[y[0]]==t[a[0]]] for x,y,z in H if {x,y,z}<=live]
                for links in product(*opts):
                    root={a:a for a in live}
                    for a,b in edges+list(links):
                        r,s=root[a],root[b]
                        root={u:r if x==s else x for u,x in root.items()}
                    split=[(root[a],root[b]) for a,b in pairs if root[a]!=root[b]]
                    vertices=sorted(set(sum(split,())))
                    gain=max(sum((a in X)!=(b in X) for a,b in split)
                             for k in range(len(vertices)+1) for X in map(set,combinations(vertices,k)))
                    saving=len(S)-len(pairs)+gain
                    assert saving<=int(q is not None)
                    if v==best and q is not None and q not in terminals:
                        assert saving==0
                        counts["strict"]+=1
                    if split:
                        a,b=next(e for e in pairs if root[e[0]]!=root[e[1]])
                        for rest in product(*(e for e in S if e!=(a,b))):
                            assert B|paid|set(rest)|{q} in bills
                            counts["swaps"]+=1
                    counts["trials"]+=1
                    counts["multiple"]+=len(S)>1
                    counts["partial"]+=bool(paid)
                    counts["split"]+=bool(split)
base=(2,9,10,12,13,23,26)
check(base,9)
print(dict(counts))
check(tuple(sorted(3*x+i for i in (0,1) for x in base)),27)
print(dict(counts))
