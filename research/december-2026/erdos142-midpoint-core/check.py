from itertools import combinations
from collections import Counter
def subsets(S):
    for j in range(len(S)+1):
        yield from map(set,combinations(sorted(S),j))
def free(S):return not any(2*y-x in S for x,y in combinations(sorted(S),2))
stats=Counter()
for n in range(4,13):
    sets=[A for A in subsets(range(n)) if free(A)]
    g=max(map(len,sets))
    for E in sets:
        if len(E)<g-2:continue
        for h in range(1,n,2):
            if any(x+z-2*y in (h,-h) for x in E for y in E for z in E):continue
            U={x+h for x in E if x+h<n and x+h not in E and all(a+b!=2*(x+h) for a,b in combinations(E,2))}
            m=len(U);d=g-len(E)
            edges={(x,y):(x+y)//2 for x,y in combinations(sorted(U),2) if (x+y)%2==0 and (x+y)//2 in E}
            for T in subsets(U):
                sums=[a+b for a,b in combinations(sorted(T),2) if (a,b) in edges]
                if len(sums)==len(T)*(len(T)-1)//2:assert len(set(sums))==len(sums)
                assert len(T)<=d+len(set(sums))
            def rainbow(F):
                labels=set()
                comps={x:{x} for x in U}
                for x,y in F:
                    if edges[x,y] in labels or y in comps[x]:return False
                    labels.add(edges[x,y])
                    group=comps[x]|comps[y]
                    for v in group:comps[v]=group
                return True
            assert any(rainbow(F) for F in combinations(edges,max(m-d,0)))
            stats['tests']+=1
            stats['edges']+=len(edges)
            if m>d:stats['nontrivial']+=1
print(stats)
