from itertools import combinations,product
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from find import words,cost
counts=Counter()
def blocks(F):
    if not F:
        yield ()
        return
    w,*rest=F
    for groups in blocks(rest):
        yield ((w,),)+groups
        for i,G in enumerate(groups):
            if set(w[1]).intersection(*(r[1] for r in G)):
                yield groups[:i]+(G+(w,),)+groups[i+1:]
def bound(groups,E):
    @lru_cache(None)
    def go(i,used):
        if i==len(groups):return 0
        G=groups[i]
        common=set.intersection(*(set(w) for _,w in G))
        c=1 if len(common)>=2 else len({h for h,_ in G})
        a=c+go(i+1,used)
        for j,e in enumerate(E):
            if common.intersection(e) and not (used>>j)&1:
                a=min(a,go(i+1,used|1<<j))
        return a
    return go(0,0)
def target(A,N,h):
    sites={2*x:x for x in A}
    sites.update({2*x+h:x for x in A if 2*x+h<N})
    return {(h,tuple(sorted({sites[x],sites[x+d],sites[x+2*d]}))) for x in sites for d in range(1,N,2) if x+d in sites and x+2*d in sites}
def edges(A):
    return [t for t in combinations(A,3) if t[0]+t[2]==2*t[1]]
def remaining(F,O):
    return {w for w in F if set(O).isdisjoint(w[1])}
for n in range(3,12):
    sets=[tuple(i for i in range(n) if s>>i&1) for s in range(1<<n)]
    g=max(len(A) for A in sets if not edges(A))
    for t in [Q(1),Q(6,5),Q(3,2),Q(19,10)]:
        best=max(len(A)-len(edges(A))/t for A in sets)
        for A in sets:
            E=edges(A)
            if len(A)-len(E)/t!=best:continue
            assert len(set().union(*E))==3*len(E)
            d=g-len(A)+len(E)
            assert 0<=d<=(1-1/t)*g/2
            counts['optimizer_prices']+=1
            if not E:continue
            for N in [2*n,2*n-1]:
                for H in [(1,3),(3,5),(5,7)]:
                    F=set().union(*(words(A,N,h) for h in H))
                    assert F==set().union(*(target(A,N,h) for h in H))
                    counts['row_checks']+=1
                    if len(F)>6:continue
                    opt=min(cost(remaining(F,O))[0] for O in product(*E))
                    ans=[]
                    for groups in blocks(sorted(F)):
                        ans.append(bound(groups,E))
                        counts['groupings']+=1
                    assert min(ans)==opt
                    counts['exact_retained']+=1
A=(0,1,3,4,6,7)
F=target(A,16,1)|target(A,16,3)
for O in product(*edges(A)):
    W=remaining(F,O)
    v=cost(W)[0]
    a,b=[cost({w for w in W if w[0]==h})[0] for h in (1,3)]
    u=min(4,2+a,2+b,v)
    if O==(0,7):
        assert (a,b,v,u)==(2,2,3,3)
        groups=[]
        for S in [(0,),(7,),(1,4),(3,6),(3,4)]:
            G={w for w in F if set(S)<=set(w[1])}
            groups.append(tuple(G))
            F=F-G
        assert not F and bound(groups,edges(A))==3
        F=set().union(*groups)
    print(O,'single',a,b,'joint',v,'capped',u)
print(dict(counts))
