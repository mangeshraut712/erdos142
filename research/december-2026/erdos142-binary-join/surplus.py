from row_switch import rows
from functools import lru_cache
from itertools import combinations,product
@lru_cache(None)
def solve(edges):
    if not edges:return 0,0
    a,b=edges[0]
    l=solve(tuple(e for e in edges if a not in e))
    r=solve(tuple(e for e in edges if b not in e))
    choices=[solve(tuple(e for e in edges if a not in e and v not in e))[1]+1 for pair in edges if a in pair for v in pair if v!=a]
    return 1+min(l[0],r[0]),max([l[1]]+choices)
def maximal_rows(n):
    end=[sum(1<<(2*(x+j*d)) for j in range(3)) for d in range(1,n) for x in range(n-2*d)]
    def walk(i,A):
        if i==n:
            if all(any((A|1<<(2*j))&e==e for e in end) for j in range(n) if not A>>(2*j)&1):yield A
            return
        yield from walk(i+1,A)
        V=A|1<<(2*i)
        if all(V&e!=e for e in end):yield from walk(i+1,V)
    return walk(0,0)
def pools(n):
    g=rows(n,3)[0].bit_count()
    O=[tuple(i for i in range(n//2) if x>>(2*i)&1) for x in maximal_rows(n//2)]
    result=set()
    for a in rows(n,3):
        E=tuple(i for i in range((n+1)//2) if a>>(4*i)&1)
        need={i for i in range(n//2) if a>>(4*i+2)&1}
        for S in O:
            if need.issubset(S):
                X=tuple(o for o in S if not any(2*o+1-e in E for e in E))
                result.add((E,X))
    return g,sorted(result)
def test(n):
    g,R=pools(n)
    worst=0; best=100; lower=100; count=0; example=None
    for (E,X),(F,Y) in product(R,repeat=2):
        U=[o for o in X if not any(2*f-o in E for f in F)]
        V=[p for p in Y if not any(2*e-p-1 in F for e in E)]
        edges=tuple([(2*x,2*y) for x,y in combinations(U,2) if any(2*e==x+y+1 for e in E)]+[(2*x+1,2*y+1) for x,y in combinations(V,2) if any(2*f==x+y+1 for f in F)]+[(2*x,2*y+1) for x in U for y in V if 2*y+1-x in E or 2*x-y in F])
        t,m=solve(edges)
        base=2*g-len(E)-len(F)-len(U)-len(V)
        best=min(best,base+t); lower=min(lower,base+m)
        if t>m:count+=1
        if t-m>worst:
            worst=t-m; example=(E,X,F,Y,edges,t,m,base)
    assert R
    print(n,g,len(R),count,worst,best,lower,example,flush=True)
if __name__=='__main__':
    for n in range(6,35):test(n)
