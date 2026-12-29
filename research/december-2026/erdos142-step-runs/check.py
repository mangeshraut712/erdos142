from itertools import combinations
from collections import Counter
from functools import lru_cache
def aps(A,k):
    for x,y in combinations(sorted(A),2):
        E=tuple(x+i*(y-x) for i in range(k))
        if all(a in A for a in E):yield E
def cover(F):
    @lru_cache(None)
    def dp(G):
        if not G:return 0
        return 1+min(dp(frozenset(e for e in G if x not in e)) for x in min(G,key=len))
    return dp(frozenset(F))
def match(F):
    mate={}
    def go(x,seen):
        for y in F[x]:
            if y in seen:continue
            seen.add(y)
            if y not in mate or go(mate[y],seen):
                mate[y]=x
                return True
        return False
    return sum(go(x,set()) for x in F)
stats=Counter()
for k in (3,4,5,6):
    for n in range(k,11):
        for g in range(n,0,-1):
            sets=[set(T) for T in combinations(range(n),g) if not list(aps(T,k))]
            if sets:break
        for A in sets:
            G={}; F=[];active=set()
            for h in (1,3,5):
                W={2*x:x for x in A}|{2*x+h:x for x in A if 2*x+h<2*n}
                for E in aps(W,k):
                    d=E[1]-E[0]
                    if d%2==0:continue
                    T=tuple(W[x] for x in E)
                    F.append(frozenset([('l',h,x) for x in T]+[('p',x,y) for x,y in combinations(sorted(set(T)),2)]))
                    a,b=T[::2],T[1::2]
                    def key(S):
                        if len(S)==1:return ('l',h,S[0])
                        x=S[0]
                        while x-d in A:x-=d
                        j=(S[0]-x)//d
                        return ('p',d,x,j//(len(S)-1))
                    i,j=key(a),key(b)
                    G.setdefault(i,set()).add(j)
                    active.add((h,i,j))
            v=match(G)
            if len(F)<=14:
                assert cover(F)<=v
                stats['exact']+=1
            if v<len(active):stats['smaller']+=1
            stats['sets']+=1
    print(k,stats)
for k in (4,5,6):
    I=[0,2,4]; H=[1,3,5]
    for mask in range(1,256):
        V={x for x in range(8) if mask>>x&1}
        rows={}
        for t in I:
            U={x+t*(x%2) for x in V}
            rows[t]=next(set(S) for j in range(len(U),-1,-1) for S in combinations(sorted(U),j) if not list(aps(S,k)))
        def token(U,x,d,j):
            y=x
            while y-d in U:y-=d
            return y,(x-y)//d//(j-1)
        a,b=(k+1)//2,k//2
        for d in range(1,13,2):
            def profile(j):
                P=[(t,x) for t,U in rows.items() for x in U if all(x+i*d in U for i in range(j))]
                return len(P),len({(t,token(rows[t],x,d,j)) for t,x in P})
            p,q=profile(a); r,s=profile(b)
            total=0
            for t,A in rows.items():
                for u,B in rows.items():
                    for h in H:
                        T={2*x for x in A}|{2*x+h for x in B}
                        G={}
                        for x in A:
                            if all(2*x+i*d in T for i in range(k)):
                                y=(2*x+d-h)//2
                                assert h==d-2*(y-x)
                                G.setdefault(token(A,x,d,a),set()).add(token(B,y,d,b))
                        total+=match(G)
            assert total<=min(p*r,9*q,9*s)
            stats['step checks']+=1
print(stats)
