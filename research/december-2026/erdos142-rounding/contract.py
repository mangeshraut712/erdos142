"""Compare exact paired covers and contraction costs on actual lifts."""
from itertools import combinations,product
from functools import lru_cache
def free(A):
    return not any((x+z)%2==0 and (x+z)//2 in A for x,z in combinations(A,2))
def subsets(A):
    for j in range(len(A)+1):
        for B in combinations(A,j):yield set(B)
@lru_cache(None)
def cover(H):
    if not H:return 0
    return 1+min(cover(tuple(e for e in H if v not in e)) for v in H[0])
def test(A,h):
    odd=[]; even=[];pins=set()
    for x,z in combinations(A,2):
        for y in A:
            d=x+z-2*y
            i=int(d<0)
            if abs(d)==h:
                odd.append(((x,i),(z,i)))
                pins.add((y,1-i))
            if abs(d)==2*h:even.append(((x,i),(y,1-i),(z,i)))
    if not odd or not even:return
    O=[e for e in odd if not pins.intersection(e)]
    H=[e for e in even if not pins.intersection(e)]
    rows=O+H
    signs=[dict(zip(A,(0,)+s)) for s in product((0,1),repeat=len(A)-1)]
    optimum=len(rows)
    for s in signs:
        costs=[]
        for b in (0,1):
            chosen={(x,s[x]^b) for x in A}-pins
            active=tuple(e for e in rows if chosen.issuperset(e))
            costs.append(cover(active))
            mid={2*x+h for x in A}
            actual=min(len(D) for D in subsets(chosen) if free(mid|{2*x+2*i*h for x,i in chosen-D}))
            assert actual==costs[-1]
        optimum=min(optimum,sum(costs))
    best=len(rows);base=len(rows)
    for B in subsets(set().union(*H)):
        if B and len(B)>=best:continue
        remain=[e for e in H if not B.intersection(e)]
        for links in product((0,2),repeat=len(remain)):
            parent={x:x for x in A}
            for e,j in zip(remain,links):
                u,v=parent[e[1][0]],parent[e[j][0]]
                parent={x:v if y==u else y for x,y in parent.items()}
            score=len(B)+min(cover(tuple(e for e in O if not B.intersection(e)
                and s[parent[e[0][0]]]==s[parent[e[1][0]]])) for s in signs)
            best=min(best,score)
            if not B:base=min(base,score)
    assert best==optimum
    return 1,len(signs),int(optimum<base),int(optimum>0),int(len(set(sum(odd,())))==2*len(odd))
for h in [5,7,9,11]:
    total=[0]*5
    for A in combinations(range(2*h+3),5):
        if A[0] or len({x%h for x in A})!=5 or not free(set(A)):continue
        row=test(A,h)
        if row:total=[a+b for a,b in zip(total,row)]
    print(h,*total)
