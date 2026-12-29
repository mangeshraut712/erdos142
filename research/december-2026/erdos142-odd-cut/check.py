from itertools import combinations,product
from collections import Counter
c=Counter()
def free(A):return not any(2*y-x in A for x,y in combinations(sorted(A),2))
def subs(A):return (set(t) for j in range(len(A)+1) for t in combinations(sorted(A),j))
for n in range(3,10):
    for A in subs(range(n)):
        if not free(A):continue
        for h in range(1,n+1,2):
            defects={frozenset((x,y,z)) for x,y,z in product(A,repeat=3) if abs(x+z-2*y)==h}
            cuts=set(); grid=set()
            for b in range(h,n+1):
                T={x:x for x in A if x<b}|{x+h:x for x in A if x+h>=b}
                assert len(T)==len(A)+len(A&set(range(b-h,b)))
                cuts.update(frozenset((T[x],T[y],T[2*y-x])) for x,y in combinations(sorted(T),2) if 2*y-x in T)
                if (b-h)%((h+1)//2)==0 or b==n:
                    grid.update(frozenset((T[x],T[y],T[2*y-x])) for x,y in combinations(sorted(T),2) if 2*y-x in T)
                if not defects:
                    assert free(T)
                    B=A&set(range(b-h,b))
                    assert not any(x!=z and (x+z-2*y)%h==0 for x,y,z in product(B,repeat=3))
                c['cuts']+=1
            if not cuts<=defects:raise AssertionError()
            assert cuts==defects==grid
            c['cases']+=1
print(c)

# DF
from fractions import Fraction as F
from math import comb
def bill(W,q):
    total=F(0)
    for h in {i for i,w in W}:
        for x in set().union(*(w for i,w in W if h==i)):
            E={w-{x} for i,w in W if i==h and x in w}
            V=set().union(*E)
            n=len(V)
            direct=sum((F(1,(n+1)*comb(n,len(S))) for S in subs(V) if any(e<=S for e in E)),F())
            val=F()
            for T in subs(E):
                if T:val+=F((-1)**(len(T)+1),1+len(set().union(*T)))
            assert val==direct
            total+=val
            if val<sum((F((-1)**(j+1)*comb(len(E),j),2*j+1) for j in range(1,len(E)+1)),F()):c['strict']+=1
            for y,z in E:
                a,b=(y-x)%q,(z-x)%q
                assert (a+b)%q==0 or (2*a-b)%q==0 or (a-2*b)%q==0
    return total
from functools import lru_cache
@lru_cache(None)
def opt(W):
    if not W:return 0
    h,w=next(iter(W))
    return 1+min([opt(frozenset((j,R) for j,R in W if j!=h or x not in R)) for x in w]+[opt(frozenset((j,R) for j,R in W if not set(p)<=R)) for p in combinations(w,2)])
c=Counter()
for n in range(6,17):
    for k in range(n,0,-1):
        L=[set(t) for t in combinations(range(n),k) if free(set(t))]
        if L:break
    for A in L:
        for q in range(3,2*n,2):
            if len({x%q for x in A})!=k:continue
            W=set()
            for h in range(q,2*n,2*q):
                Y={2*x+j*h:x for x in A for j in (0,1) if 2*x+j*h<2*n}
                W.update((h,frozenset((Y[x],Y[y],Y[2*y-x]))) for x,y in combinations(sorted(Y),2) if 2*y-x in Y)
            if not W:continue
            C=Counter(p for h,w in W for p in combinations(sorted(w),2))
            v=bill(W,q)
            best=min(len(P)+bill({(h,w) for h,w in W if all(not set(p)<=w for p in P)},q) for P in subs([p for p in C if C[p]>1]))
            a=opt(frozenset(W))
            assert a<=best
            c['exact']+=int(best)==a
            c['instances']+=1
            c['better']+=best<v
print(c)
