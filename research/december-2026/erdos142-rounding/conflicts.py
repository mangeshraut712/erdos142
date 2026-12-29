"""Finite test of (370) with genuine parents, ordinary projection, same heights."""
from itertools import combinations,permutations
from fractions import Fraction as F
from random import Random
from collections import Counter
rng=Random(588)
for k in range(3,7):
    n=2*k+1 if k==4 else 2*k+2
    def free(A):
        return all(not all(x+i*(y-x) in A for i in range(k)) for x,y in combinations(sorted(A),2))
    for size in range(n,0,-1):
        opt=[set(a) for a in combinations(range(n),size) if free(set(a))]
        if opt:break
    tests=conditions=overlap=survive=0
    for A,B in list(combinations(opt,2))[:50]:
        C=A&B
        edges=set()
        for x,y in combinations(sorted(A|B),2):
            ap={x+j*(y-x) for j in range(k)}
            if ap<=A|B:
                edges.add((min(ap&(A-B)),min(ap&(B-A))))
        left=sorted(A-B)
        match=next(dict(zip(left,right)) for right in permutations(sorted(B-A))
                   if all(e in edges for e in zip(left,right)))
        reach={(v,match[u]) for u,v in edges}
        for t in sorted(B-A):
            reach|={(i,j) for i,a in reach for b,j in reach if a==t==b}
        for h in (1,3,5):
            src={2*x+t:x for x in A|B for t in (0,h)}
            rows={frozenset(src[x+j*(y-x)] for j in range(k))
                  for x,y in combinations(sorted(src),2) if (y-x)%2 and
                  all(x+j*(y-x) in src for j in range(k))}
            if not rows:continue
            rows=sorted(rows,key=sorted)
            w=[rng.choice(sorted(row-C)) if row-C else None for row in rows]
            res=[{('x',u) for u in row}|{('p',a,b) for a,b in combinations(sorted(row),2)} for row in rows]

            clauses=[r for r,v in zip(res,w) if v==None]
            for (r,v),(s,u) in combinations(zip(res,w),2):
                if (match.get(v),u) in reach or (match.get(u),v) in reach:
                    clauses.append(r|s)
                    overlap+=bool(r&s)
            values={a:F(rng.randrange(8),10) for a in sorted(set.union(*res))}
            def weight(r):return sum((values[a] for a in r),F(0))
            scale=min((weight(r) for r in clauses),default=F(1))
            if not scale:continue
            low=[v for r,v in zip(res,w) if 2*weight(r)<scale]
            assert None not in low
            keep={i for j,i in reach if any(match.get(v)==j for v in low)}
            Y=C|keep|{u for u in left if match[u] not in keep}
            assert len(Y)==size and free(Y)
            assert all(v not in Y for v in low)
            assert all(2*weight(r)>=scale for row,r in zip(rows,res) if row<=Y)
            tests+=1
            conditions+=len(clauses)
            survive+=sum(row<=Y for row in rows)
    print(k,n,size,len(opt),tests,conditions,overlap,survive)
