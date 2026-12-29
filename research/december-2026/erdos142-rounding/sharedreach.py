"""Check shared slot covers and the internal cover bound of FD."""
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
    for bits in product((0,1),repeat=len(A)-1):
        s=dict(zip(A,(0,)+bits))
        cut=[e for e in O if s[e[0][0]]!=s[e[1][0]]]
        if not cut:continue
        B={e[0] for e in O if e not in cut}
        rows=[e for e in H if not B.intersection(e)]
        def active(t):
            return [e for e in rows if t[e[0][0]]==t[e[2][0]]!=t[e[1][0]]]
        R=active(s)
        if not R:continue
        K={e[1] for e in R}
        links=[[(e[1],v) for v in (e[0],e[2]) if s[e[1][0]]==s[v[0]]] for e in rows if e not in R]
        W=cover(tuple(R))
        counts['switches']+=1
        counts['smaller']+=len(W)<len(K)
        for L in product(*links):
            groups={u:{u[0]}|{v[0] for a,v in L if a==u} for u,v in L}
            for e in R:
                u=next(v for v in e if v in W)
                if u!=e[1]:
                    groups.setdefault(u,{u[0]}).update([e[0][0],e[2][0]])
            U={v for e in cut if not B.intersection(e) for v,i in e}
            seen=set()
            while True:
                F={u for u,G in groups.items() if G&U and G-U}
                assert F.isdisjoint(seen)
                seen.update(F)
                inside=tuple(e for e in R if all(v in U for v,i in e))
                Z=cover(inside)
                private={u for u in W if any(W.intersection(e)=={u} for e in inside)}
                restricted=next(k for k in range(len(W)+1) if any(all(set(S).intersection(e) for e in inside)
                                for S in combinations(W,k)))
                assert len(W)-restricted<=2*(len(B)+len(W)-optimum+len(F))
                if len(B)+len(W)==optimum and not F:assert private==W
                if len(B)+len(W)==optimum and not F:counts["optimal_terminal"]+=1
                T=[set(),set()]
                for b in (0,1):
                    t={v:s[v] if v in U else b for v in A}
                    for e in active(t):
                        if F.intersection(e) or e in inside:continue
                        assert e in R
                        u=next(v for v in e if v in W)
                        assert b==s[u[0]]^(u[0] in U)
                        T[b].add(u)
                    for j in (0,1):
                        X={2*v+h for v in A}|{2*v+2*h*(t[v]^j) for v in A
                                               if (v,t[v]^j) not in P|B|F|T[b]|Z}
                        assert all((x+z)%2 or (x+z)//2 not in X for x,z in combinations(X,2))
                assert T[0].isdisjoint(T[1])
                counts['layers']+=1
                counts['boundary']+=bool(F)
                counts['internal']+=bool(Z)
                if not F:break
                U.update(*(groups[u] for u in F))
for h in (7,9,11):
    for tail in combinations(range(1,2*h+3),6):
        A=(0,)+tail
        if len({v%h for v in A})==7 and all((x+z)%2 or (x+z)//2 not in A for x,z in combinations(A,2)):
            check(A,h)
print(dict(counts))
