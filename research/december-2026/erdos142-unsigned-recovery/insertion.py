from itertools import combinations
from collections import defaultdict,Counter
from math import log2
def free(S):
    return all(2*y-x not in S for x,y in combinations(sorted(S),2))
def maxima(n):
    for k in range(n,0,-1):
        L=[set(t) for t in combinations(range(n),k) if free(set(t))]
        if L:return L
def I(r):
    u=1.
    for j in range(1,r+1):u*=2*j/(2*j+1)
    return u
def term(A,x,q,n):
    z=x+2*q
    if z>=n:return 0
    a=A-{x}
    E=[(y,w) for y,w in combinations(a,2) if not free({y,w,z})]
    assert E
    return I((len(E)+4)//5)
c=Counter()
for n in range(6,21):
    L=maxima(n)
    for q in [3,5,7,9]:
        F=defaultdict(list)
        for A in L:
            C=Counter(x%q for x in A)
            B={x for x in A if C[x%q]>1}
            V={x%q:x for x in A-B}
            key=tuple(sorted(B)),tuple(sorted(x%(2*q) for x in V.values()))
            F[key].append((A,V))
        for G in F.values():
            if not G[0][1]:continue
            for A,V in G:
                for x in V.values():
                    for s in (1,-1):
                        if 0<=x+s*2*q<n:
                            if s==1:term(A,x,q,n)
                            else:term({n-1-z for z in A},n-1-x,q,n)
                            c['blockers']+=1
            c['families']+=1
            if len(G)<2:continue
            c['multiple']+=1
            for i,(A,V) in enumerate(G):
                for B,U in G[:i]:
                    R=[r for r in V if V[r]!=U[r]]
                    assert len(R)>=2
                    for x in R:
                        assert not free((A-{V[x]})|{U[x]})
                    c['pairs']+=1
                    if all(abs(V[r]-U[r])==2*q for r in R):
                        c['adjacent']+=1
                        if c['adjacent']==1:print(n,q,sorted(A),sorted(B))
print(c)
