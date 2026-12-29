"""Check the two recolorings against actual repaired progressions."""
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
        for L in product(*links):
            U={v for e in cut for v,i in e}
            while True:
                groups={u:{u[0]}|{v[0] for a,v in L if a==u} for u,v in L}
                F={u for u,W in groups.items() if W&U and W-U}
                Z={e[1] for e in R if all(v in U for v,i in e)}
                costs=[]
                for b in (0,1):
                    t={v:s[v] if v in U else b for v in A}
                    W={e[1] for e in active(t)}
                    assert W<=K|F
                    costs.append(W-F)
                    for j in (0,1):
                        X={2*v+h for v in A}|{2*v+2*h*(t[v]^j) for v in A
                                               if (v,t[v]^j) not in P|B|F|W}
                        assert all((x+z)%2 or (x+z)//2 not in X for x,z in combinations(X,2))
                assert costs[0]&costs[1]<=Z
                assert sum(map(len,costs))<=len(K)+len(Z)
                counts['layers']+=1
                counts['boundary']+=bool(F)
                counts['improved']+=len(F)+max(map(len,costs))<len(K) or 2*len(F)+len(Z)<len(K)
                if not F:break
                U|={w[0] for u,v in L if u in F for w in (u,v)}
for h in (7,9,11):
    for tail in combinations(range(1,2*h+3),6):
        A=(0,)+tail
        if len({v%h for v in A})==7 and all((x+z)%2 or (x+z)//2 not in A for x,z in combinations(A,2)):
            check(A,h)
print(dict(counts))
