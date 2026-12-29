from itertools import combinations
from certify import search
def check(p):
    def add(a,b):
        return {(2*a-b)%p,(2*b-a)%p,((a+b)*((p+1)//2))%p}
    E=frozenset((0,1,2))
    def edges(C):
        return {frozenset((a,b,c)) for a,b in combinations(C,2) for c in add(a,b)}
    seen=set()
    for i in (0,1):
        for u in range(3,p):
            for v in add(i,u):
                if v<=u:continue
                F=frozenset((i,u,v))
                for j in E-{i}:
                    for k in (u,v):
                        for w in add(j,k)-{i}:
                            G=frozenset((j,k,w))
                            C=E|F|G
                            if (C,F) in seen:continue
                            seen.add((C,F))
                            # Enumerate every family containing E and F and a third edge on C.
                            # A third edge must cover all remaining vertices of C.
                            H=edges(C)
                            for g in H:
                                if i in g or not g&E or not g&F or E|F|g!=C:continue
                                seed=[E,F,g]
                                search(seed,[e for e in H-set(seed) if all(e&f for f in seed)])
    return len(seen)
for p in range(3,193,2):
    if any(p%i==0 for i in range(2,p)):continue
    try:print(p,check(p),flush=True)
    except AssertionError as exc:print(p,'counterexample',exc,flush=True)
