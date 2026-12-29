"""Exhaustive residual graph and extension checks for FK."""
from itertools import combinations,product
from collections import Counter
counts=Counter()
def components(V,E):
    parent=dict(zip(V,V))
    for x,y in E:
        a,b=parent[x],parent[y]
        parent={i:a if k==b else k for i,k in parent.items()}
    return [set(i for i in V if parent[i]==a) for a in set(parent.values())]
def star(V,E):
    return len(V)<=1 or any(all(x in e for e in E if e[0] in V) for x in V)
V=set(range(6))
pairs=list(combinations(sorted(V),2))
for mask in range(1<<len(pairs)):
    E=[e for j,e in enumerate(pairs) if mask>>j&1]
    for n in (4,5,6):
        T=set(range(n))
        cross=[(x,y) for x,y in E if y<n and x%2!=y%2]
        if not all(star(C,cross) for C in components(T,cross)):continue
        A=set(sum(cross,()))
        parts=components(V,[e for e in E if e not in cross])
        if any(len({x%2 for x in C&T})>1 or (C&A and len(C&T)>1) for C in parts):continue
        for C in components(V,E):
            L=C&T
            if len({x%2 for x in L})<2:continue
            assert star(L,cross)
            assert all((x,y) in cross for x,y in combinations(sorted(L),2) if x%2!=y%2)
            counts["mixed"]+=1
        counts["residual"]+=1
# Abstract six disjoint two-site paths. Tips may be on a path or external.
paths=[{2*i,2*i+1} for i in range(6)]
for tips in product(range(7),repeat=6):
    if any(v==i for i,v in enumerate(tips)):continue
    K=max(Counter(tips).values())
    E=[(i,j) for i,j in pairs if tips[i]==tips[j] or tips[i]==j or tips[j]==i]
    left=V.copy()
    while left:
        d,i=min((sum(i in e and set(e)<=left for e in E),i) for i in left)
        assert d<=K+1
        left.remove(i)
    counts["extensions"]+=1
print(dict(counts))
