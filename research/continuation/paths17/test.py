from itertools import combinations,product
from collections import Counter,deque
from math import isqrt
assert __debug__
def aps(A):
    return [(x,y,2*y-x) for x,y in combinations(sorted(A),2) if 2*y-x in A]
def graph(L,Y):
    U=set().union(*L)
    adj={2*x+b:[] for x in U for b in range(2)}
    def clause(a,b,Z):
        adj[a^1].append((b,Z))
        adj[b^1].append((a,Z))
    for T in L:
        for x,z in combinations(T,2):
            clause(2*x,2*z,())
    for T in aps(U|Y):
        Z=set(T)&Y
        if Z:
            V=sorted(set(T)-Z)
            clause(2*V[0]+1,2*V[-1]+1,tuple(Z))
    return adj
def paths(adj,x,h):
    q=deque([x])
    seen={x:(0,{x//2},set())}
    while q:
        a=q.popleft()
        d,U,Y=seen[a]
        if d==h:continue
        for b,Z in adj[a]:
            if b not in seen:
                seen[b]=(d+1,U|{b//2},Y|set(Z))
                q.append(b)
    return seen
def erase(G,sites,Y):
    return {a:[(b,Z) for b,Z in A if b//2 not in sites and Y.isdisjoint(Z)] for a,A in G.items() if a//2 not in sites}
def solve(G,L,Y,h):
    pay=set()
    omit=set()
    starts=set()
    for a in G:
        if a%2:continue
        if all((b^1) in paths(G,b,2*h) for b in (a,a+1)):starts.add(a//2)
    b=0
    while True:
        for a in G:
            if a%2:continue
            P=paths(G,a,2*h).get(a^1)
            R=paths(G,a^1,2*h).get(a)
            if P and R:
                T=P[1]|R[1]
                X=set().union(*(set(t) for t in L if T.intersection(t)))
                Z=P[2]|R[2]
                assert X.isdisjoint(pay) and Z.isdisjoint(omit) and len(X)+len(Z)<=20*h
                pay.update(X)
                omit.update(Z)
                G=erase(G,X,Z)
                b+=1
                break
        else:break
    v=len(G)//2
    extra=set()
    D=set()
    while G:
        a=next(iter(G))
        if a^1 in paths(G,a,2*h):a^=1
        P=paths(G,a,h)
        assert all(x^1 not in P for x in P)
        B={a}
        for i in range(1,h+1):
            F={x for x in P if P[x][0]==i}
            if (len(F)+len(B))**h<=v*len(B)**h:break
            B.update(F)
        else:raise AssertionError
        extra.update(x//2 for x in F)
        D.update(x//2 for x in B if x%2)
        G=erase(G,{x//2 for x in B|F},set())
    if v:assert (len(extra)+v)**h<=v**(h+1)
    for t in L:
        assert len(D.intersection(t))<=1
        if not D.intersection(t):D.add(t[0])
    U=set().union(*L)
    W=(U-pay-D-extra)|(Y-omit)
    assert not aps(W) and len(W)>=2*len(L)+len(Y)-len(pay)-len(omit)-len(extra)
    return b,len(starts),len(extra)
def exhaust(n):
    I=set(range(n))
    masks=[sum(1<<x for x in T) for T in aps(I)]
    free=[all(a&m!=m for m in masks) for a in range(1<<n)]
    rank=max(i.bit_count() for i,x in enumerate(free) if x)
    for a in range(1,1<<n):
        s,r=divmod(a.bit_count(),3)
        if r:continue
        U={i for i in I if a>>i&1}
        L=aps(U)
        if len(L)!=s or set().union(*L)!=U:continue
        V=((1<<n)-1)^a
        y=V
        plans=[sum(1<<x for x in P) for P in product(*L)]
        while y:
            if free[y]:
                Y={i for i in I if y>>i&1}
                sat=any(free[(a^d)|y] for d in plans)
                G=graph(L,Y)
                for h in (1,2,3,6,80):
                    b,k,c=solve(G,L,Y,h)
                    if h>=3*s:assert (b==0)==sat
                    for cost in (20*h*b,k):
                        assert max(0,len(Y)+2*s+3*s-rank-cost)**h<=(3*s)**(h+1)
                    count[h,b>0,c>0]+=1
            y=(y-1)&V
if __name__=='__main__':
    count=Counter()
    for n in range(3,14):exhaust(n)
    print(sum(count.values()),sorted(count.items()))
