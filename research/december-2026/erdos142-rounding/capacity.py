"""Exhaustive finite checks for EH. No asymptotic input."""
from itertools import combinations
from fractions import Fraction
for k,n in [(3,5),(4,6),(5,6)]:
    edges=list(map(set,combinations(range(n),k)))
    covers=[set(x) for j in range(n+1) for x in combinations(range(n),j)]
    count=saturated=0
    for mask in range(1<<len(edges)):
        H=[e for i,e in enumerate(edges) if mask>>i&1]
        F=[]
        deg=[0]*n
        for e in H:
            if max(deg[x] for x in e)<k:
                F.append(e)
                for x in e:deg[x]+=1
        S={x for x in range(n) if deg[x]==k}
        C=S|{min(e) for e in F if not S&e}
        assert all(e&C for e in H)
        tau=next(len(c) for c in covers if all(e&c for e in H))
        assert tau<=len(C)<=len(F)
        count+=1
        saturated+=bool(S)
    K=k*(k-1)//2
    bound=1+k*(k-1)+K*(K-1)
    print(k,count,saturated,bound,Fraction(16*k,bound))
