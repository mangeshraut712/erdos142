from itertools import combinations,product
from math import gcd
from functools import lru_cache
def triples(S):
    return [ (x,y,2*y-x) for x,y in combinations(sorted(S),2) if 2*y-x in S]
@lru_cache(None)
def cover(F):
    if not F:return 0
    return 1+min(cover(frozenset(e for e in F if x not in e)) for x in next(iter(F)))
def test(A,h,u,c):
    r={x:((u-2)*x+c)%h for x in A}
    T={2*x+r[x]+i*h:(x,i) for x in A for i in (0,1)}
    assert len(T)==2*len(A)
    bad=set()
    for x,z in combinations(A,2):
        for y in A:
            d=x+z-2*y
            if abs(d)!=h:continue
            if not all(d*(r[t]-r[y])>0 for t in (x,z)):
                bad.add(frozenset((x,y,z)))
    actual=triples(T)
    assert bad=={frozenset(T[x][0] for x in t) for t in actual}
    for t in actual:
        x,y,z=(T[v][0] for v in t)
        assert T[t[1]][1]==(x+z-2*y>0)
    return cover(frozenset(bad)),cover(frozenset(frozenset(t) for t in actual))
best=0;count=0
for n in range(4,15):
    for g in range(n,0,-1):
        sets=[T for T in combinations(range(n),g) if not triples(T)]
        if sets:break
    for A in sets:
        for h in range(3,n+1,2):
            base=test(A,h,2,0)
            for u in range(h):
                if gcd(u,h)>1:continue
                for c in range(h):
                    price=test(A,h,u,c)
                    for y,sign in product(A,[1,-1]):
                        ends=[v for x,z in combinations(A,2) if x+z-2*y==sign*h for v in [x,z]]
                        residues=[(sign*(u-2)*(v-y))%h for v in ends]
                        m=h if 0 in residues else max(residues,default=0)
                        ry=((u-2)*y+c)%h
                        assert any(sign*(((u-2)*v+c)%h-ry)<=0 for v in ends)==(ry>=h-m if sign==1 else ry<m)
                    count+=1
                    if base[1]-price[1]>best and base[0]>price[0]:
                        best=base[1]-price[1]
                        print(n,A,h,u,c,base,price)
print(count)

# DI. Check the source and clipped physical rows independently.
from math import factorial
def runs(A,k):
    return {tuple(x+i*(y-x) for i in range(k)) for x,y in combinations(sorted(A),2)
            if all(x+i*(y-x) in A for i in range(2,k))}
cases=0
for k in range(3,9):
    for m,r in product(range(1,5),range(1,5)):
        B=8*k
        t=m*r
        q=1+100*k*B**t*factorial(k)
        H=[(2*i+1)*q for i in range(m)]
        arms=[tuple(j*B**i+j//2*H[i//r] for j in range(k)) for i in range(t)]
        A=set().union(*arms)
        assert len(A)==1+t*(k-1) and not runs(A,k)
        assert len({x%q for x in A})==len(A)
        for i,h in enumerate(H):
            Y={2*x+e*h:x for x in A for e in (0,1)}
            W={tuple(Y[y] for y in row) for row in runs(Y,k)}
            assert W==set(arms[i*r:(i+1)*r])
            cases+=1
print('DI heights',cases)
