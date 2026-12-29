from itertools import combinations,product
from collections import Counter
c=Counter()
def subsets(S):
    return (set(t) for j in range(len(S)+1) for t in combinations(sorted(S),j))
def aps(S,k):
    return [(a,)+tuple(a+i*(b-a) for i in range(1,k)) for a,b in combinations(sorted(S),2) if all(a+i*(b-a) in S for i in range(2,k))]
def mixed(S,k,h,n):
    T={2*x:x for x in S}|{2*x+h:x for x in S if 2*x+h<2*n}
    return {tuple(T[x] for x in E) for E in aps(T.keys(),k) if (E[1]-E[0])%2}
def hit(F):
    return next(len(D) for D in subsets(set().union(*F)) if all(D&e for e in F))
def network(V,t,h,n,k):
    U=V|{x+t for x in V}
    a=lambda y:y if y in V else y-t
    active=lambda y:(a(y)%2)==(y not in V)
    arcs=[]; labels=[]
    for E in aps(U,k):
        opts=[(x,y) for x in E if x not in V for y in E if y in V]
        x,y=min(opts,key=lambda p:all(map(active,p)))
        arcs.append((a(x),a(y)))
        if active(x) and active(y):
            assert all(map(active,E))
            labels.append(E)
    for E in mixed(U,k,h,n):
        x=min(E,key=active)
        arcs.append((-1,a(x)) if x in V else (a(x),-2))
        if active(x):
            assert all(map(active,E))
            labels.append(E)
    for E in labels:
        for i in range(k-2):
            x,y,z=map(a,E[i:i+3])
            assert abs(x+z-2*y) in (3*h,5*h,8*h)
    def ok(D):
        S={-1}
        for _ in range(len(V)+1):
            S.update(y for x,y in arcs if x in S and y not in D)
        return -2 not in S
    cut=next(len(D) for D in subsets(V) if ok(D))
    def trace(x,P):
        if x==-2:
            yield P
            return
        for y in {v for u,v in arcs if u==x and v not in P}:
            yield from trace(y,P|({y} if y>=0 else set()))
    paths=list(trace(-1,set()))
    assert any(sum(map(len,P))==len(set().union(*P)) for P in combinations(paths,cut))
    c['cuts']+=1
    c['positive']+=cut>0
    c['labels']+=len(labels)
    return cut
def exact(A,V,t,h,n,k):
    F=A-V
    U=A|{x+t for x in V}
    L=[[(x-t,y) for x in E if x not in A for y in E if y in A] for E in aps(U,k)]
    R=[sorted(set(E)) for E in mixed(U-F,k,h,n)]
    if len(L)>5 or len(R)>5:return
    opt=len(V)
    for S in subsets(V):
        Y=(A-S)|{x+t for x in S}
        if not aps(Y,k):opt=min(opt,hit([set(e) for e in mixed(Y-F,k,h,n)]))
    best=len(V)
    for proj in product(*L):
        for w in product(*R):
            charge=len(V)
            for D in subsets(set(w)):
                S={x for x in w if x in V-D}
                for _ in V:S.update(y for x,y in proj if x in S)
                if S&F or any(x not in A and x not in D and x-t in S for x in w):continue
                charge=len(D);break
            best=min(best,charge)
            c['assignments']+=1
    assert best==opt
    initial=hit([set(e) for e in mixed(V,k,h,n)])
    if best<initial:
        c['improve']+=1
        if c['improve']==1:print('first improvement',k,n,h,sorted(A),sorted(V),initial,best)
    c['exact']+=1
    if any(y in F for e in L for x,y in e):c['boundary']+=1
for k in (3,4,5):
    for n in range(k,13):
        def rank(m):
            for j in range(m,-1,-1):
                if any(not aps(T,k) for T in combinations(range(m),j)):return j
        g=rank(n)
        for T in combinations(range(n),g):
            if aps(T,k):continue
            A=set(T)
            for h in (1,3):
                V={x for x in A if x+4*h<n and x+4*h not in A}
                if not V:continue
                if n<=10:exact(A,V,4*h,h,n,k)
                network(V,4*h,h,n,k)
    print(k,c)
