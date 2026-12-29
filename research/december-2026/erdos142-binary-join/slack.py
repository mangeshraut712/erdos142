from surplus import maximal_rows,rows,solve
from itertools import combinations,product
def compute(n):
    g=rows(n,3)[0].bit_count()
    loss=2*g-rows(2*n,3)[0].bit_count()
    def sets(m):
        for x in maximal_rows(m):
            yield from (set(c) for j in range(x.bit_count()+1) for c in combinations([i for i in range(m) if x>>(2*i)&1],j))
    O=[tuple(i for i in range(n//2) if x>>(2*i)&1) for x in maximal_rows(n//2)]
    R=set()
    for E in sets((n+1)//2):
        for S in O:
            X=tuple(o for o in S if not any(2*o+1-e in E for e in E))
            h=solve(tuple((x,y) for x,y in combinations(X,2) if any(2*e==x+y+1 for e in E)))[0]
            d=g-len(E)-len(X)+h
            if d<=2:R.add((tuple(sorted(E)),X,d))
    best=[100]*3;lower=[100]*3
    for (E,X,d),(F,Y,e) in product(R,repeat=2):
        if d+e>2:continue
        U=[o for o in X if not any(2*f-o in E for f in F)]
        V=[p for p in Y if not any(2*a-p-1 in F for a in E)]
        base=2*g-len(E)-len(F)-len(U)-len(V)
        if base>=best[d+e] and base>=lower[d+e]:continue
        t,m=solve(tuple([(2*x,2*y) for x,y in combinations(U,2) if any(2*a==x+y+1 for a in E)]+[(2*x+1,2*y+1) for x,y in combinations(V,2) if any(2*f==x+y+1 for f in F)]+[(2*x,2*y+1) for x in U for y in V if 2*y+1-x in E or 2*x-y in F]))
        for i in range(d+e,3):
            best[i]=min(best[i],base+t)
            lower[i]=min(lower[i],base+m)
    assert min(best)>=loss
    print(n,loss,best,lower,flush=True)
for n in range(6,19):compute(n)
