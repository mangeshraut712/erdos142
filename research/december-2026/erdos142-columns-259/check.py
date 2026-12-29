from itertools import combinations,product
from functools import lru_cache
from collections import Counter
stats=Counter()
examples={}
def maxima(n):
    best=[()]
    def extend(A,z):
        if len(A)+n-z<len(best[0]): return
        if z==n:
            if len(A)>len(best[0]): best.clear()
            best.append(A)
            return
        if not any(2*y-z in A for y in A): extend(A+(z,),z+1)
        extend(A,z+1)
    extend((),0)
    if n<=12:
        candidates=[tuple(i for i in range(n) if mask>>i&1) for mask in range(1<<n)]
        free=[A for A in candidates if all(x+z!=2*y for x,y,z in combinations(A,3))]
        assert set(best)=={A for A in free if len(A)==max(map(len,free))}
    return best
@lru_cache(None)
def tau(F):
    if not F:return 0
    return 1+min(tau(frozenset(W for W in F if x not in W)) for x in next(iter(F)))
def pairs(W):return set(combinations(sorted(W),2))
def words(A,h,N):
    T={2*x:x for x in A if 2*x<N}
    T.update({2*x+h:x for x in A if 2*x+h<N})
    return frozenset(frozenset((T[x],T[y],T[z])) for x,y,z in combinations(sorted(T),3) if x+z==2*y)
def price(F):
    freq=Counter(q for f in F for q in set().union(*(pairs(w) for w in f)))
    U=[q for q in freq if freq[q]>1]
    best=sum(map(tau,F))
    for i in range(1,min(len(U)+1,best)):
        if i>=best:break
        for P in combinations(U,i):
            best=min(best,i+sum(tau(frozenset(w for w in f if not pairs(w).intersection(P))) for f in F))
    return best
def modfree(T,q):
    return not any(x!=y and (2*y-x)%q in T for x in T for y in T)
def cap(F,s):
    return min((len(F)-len(I))*s+price(I) for i in range(len(F)+1) for I in combinations(F,i))
def direct(F,s):
    U=set().union(*(pairs(w) for f in F for w in f))
    best=sum(min(s,tau(f)) for f in F)
    for i in range(1,min(len(U)+1,best)):
        if i>=best:break
        for P in combinations(U,i):
            best=min(best,i+sum(min(s,tau(frozenset(w for w in f if not pairs(w).intersection(P)))) for f in F))
    return best
As={n:maxima(n) for n in range(1,19)}
r=[0]+[len(As[n][0]) for n in As]
for n in range(3,19):
    for A in As[n]:
        stats["maxima"]+=1
        for N in [2*n-1,2*n]:
            for q in range(3,min(n,9)+1,2):
                cols={i:tuple((x-i)//q for x in A if x%q==i) for i in range(q)}
                lengths=[len(range(i,n,q)) for i in cols]
                m=[len(range(2*i,N,q)) for i in cols]
                H=[t for t in (1,3,5) if q*t<n]
                F=[words(A,q*t,N) for t in H]
                local=[]
                for i,B in cols.items():
                    G=[words(B,t,m[i]) for t in H]
                    for f,b in zip(F,G):
                        assert frozenset(w for w in f if all(x%q==i for x in w))==frozenset(frozenset(i+q*x for x in w) for w in b)
                        stats['column identities']+=1
                    local.append(G)
                for mask in range(1<<q):
                    T=[i for i in cols if mask>>i&1]
                    if not modfree(T,q):continue
                    assert sum(r[lengths[i]] for i in T)<=len(A)
                    if N<=18:
                        assert sum(r[len(range(i,N,q))] for i in T)<=r[N]
                        stats['parent bounds']+=1
                    stats['source bounds']+=1
                if n>13 or len(H)<2:continue
                floor=sum(price(G) for G in local)
                cross=[frozenset(w for w in f if len({x%q for x in w})>1) for f in F]
                actual=price(F)
                assert floor<=actual<=floor+price(cross)
                stats['sandwich']+=1
                if actual<floor+price(cross):examples.setdefault('saving',(A,n,N,q,H,actual,floor,price(cross)))
                for s in [1,2]:
                    val=cap(F,s)
                    if len(H)<=2:assert val==direct(F,s)
                    stats['caps']+=1
                    if val<len(H)*s and all(F):examples.setdefault('strict',(A,n,N,q,H,s,val,F))
print(stats,examples)
for j in range(1,15):
    assert sorted(2*q+d for q in range(2**j+1,2**(j+1),2) for d in [-1,1])==list(range(2**(j+1)+1,2**(j+2),2))
print("odd tree levels 1 through 14 verified")
