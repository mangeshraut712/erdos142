from itertools import combinations, product
from collections import Counter,defaultdict
counts=Counter()
def aps(T,k):
    for a,b in combinations(sorted(T),2):
        E=tuple(a+j*(b-a) for j in range(k))
        if all(x in T for x in E):yield E
for k in (4,5,6):
    A=set(range(24))
    shifts=[0,2,4,6]
    seen=defaultdict(set)
    for t,u in product(shifts,repeat=2):
        bad=0
        for h in range(1,14,2):
            T={2*(x+(x%2)*s)+i*h:(x,i) for x in A for i,s in enumerate((t,u))}
            repeats=set()
            for E in aps(T,k):
                d=E[1]-E[0]
                if d%2==0:continue
                X=tuple(T[y][0] for y in E)
                i=T[E[0]][1]
                a,b=(u,t) if i else (t,u)
                x,y,z,w=X[:4]
                assert d==z-x+a*((z%2)-(x%2))==w-y+b*((w%2)-(y%2))
                assert (1-2*i)*h==d-2*(y-x+b*(y%2)-a*(x%2))
                if k>=5:assert X[4]-x==2*d
                if len(set(X))<k:
                    repeats.add((x,z))
                    counts['repeat']+=1
                seen[X].add((t,u,h))
                counts[k]+=1
            bad+=len(repeats)
        assert bad<=4*(k-1)*len(A)**2
    print(k,len(seen),max(map(len,seen.values())))
    assert max(map(len,seen.values()))<=(1 if k>=5 else len(shifts))
print(counts)
