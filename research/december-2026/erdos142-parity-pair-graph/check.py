from itertools import combinations
from collections import Counter
from functools import lru_cache
def free(A):
    return all(x+2*(y-x) not in A or x+3*(y-x) not in A for x,y in combinations(sorted(A),2))
def opt(n):
    for k in range(n,0,-1):
        V=[set(t) for t in combinations(range(n),k) if free(set(t))]
        if V:return V
@lru_cache(None)
def cover(E):
    if not E:return 0
    return 1+min(cover(frozenset(e for e in E if p not in e)) for p in next(iter(E)))
def match(E):
    m={}
    def aug(x,seen):
        for u,v in E:
            if x==u and v not in seen:
                seen.add(v)
                if v not in m or aug(m[v],seen):
                    m[v]=x
                    return True
        return False
    return sum(aug(x,set()) for x in sorted({u for u,v in E}))
c=Counter()
for n in range(6,15):
    for A in opt(n):
        c['maxima']+=1
        for p in [5,7,11,13]:
            for r in [0,1]:
                B=set()
                for x in sorted(A,reverse=bool(r)):
                    if all((x-y)%p for y in B):B.add(x)
                E=set()
                roles=Counter()
                seen=set()
                for h in range(p,2*n,2*p):
                    T={2*x+i*h:x for x in B for i in [0,1] if 2*x+i*h<2*n}
                    for x,y in combinations(sorted(T),2):
                        d=y-x
                        if d%2 and x+2*d in T and x+3*d in T:
                            W=[T[x+i*d] for i in range(4)]
                            if len(set(W))<4:continue
                            e=tuple(tuple(sorted(z for z in W if z%2==j)) for j in [0,1])
                            assert all(len(t)==2 for t in e)
                            E.add(e)
                            for pair in e:
                                i,j=sorted(W.index(z) for z in pair)
                                if W[i]>W[j]:i,j=3-j,3-i
                                role=(pair,i,j)
                                key=(role,tuple(W if W.index(pair[0])<W.index(pair[1]) else W[::-1]))
                                if key not in seen:
                                    seen.add(key)
                                    roles[role]+=1
                                    assert roles[role]==1
                if not E:continue
                c['graphs']+=1
                c['edges']+=len(E)
                deg=max(Counter(v for e in E for v in e).values())
                c['maxdegree']=max(c['maxdegree'],deg)
                assert deg<=4 and match(E)==cover(frozenset(E))
                c['saved']+=len(E)-match(E)
print(c)
