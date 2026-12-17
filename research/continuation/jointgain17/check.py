from itertools import combinations, permutations, product
from collections import Counter
assert __debug__
def rank(M):
    # Exact integer row elimination.
    piv={}
    for row in M:
        while any(row):
            j=next(j for j,a in enumerate(row) if a)
            if j not in piv:
                piv[j]=row
                break
            row=[a*piv[j][j]-row[j]*c for a,c in zip(row,piv[j])]
    return len(piv)
def ap(A):
    return [(a,b,2*b-a) for a,b in combinations(sorted(A),2) if 2*b-a in A]
def matrix(L,Y):
    pos={x:(i,j) for i,T in enumerate(L) for j,x in enumerate(T,-1)}
    s=len(L)
    M=[]
    for T in ap(set(pos)|Y):
        if not Y.intersection(T):continue
        v=[0]*(2*s)
        for x,c in zip(T,[1,-2,1]):
            if x in pos:
                i,j=pos[x]
                v[i]+=c
                v[s+i]+=c*j
        M.append(v)
    return M
def defect(M,s):
    return rank(M)-rank([v[:s] for v in M])
def audit(L,Y,best):
    s=len(L)
    M=matrix(L,Y)
    d=defect(M,s)
    counts[d==0,best<2*s]+=1
    assert best>=2*s-2*d-(s-d)//2
    if d==0:
        bad=[]
        for i,j in combinations(range(s),2):
            for T in permutations(L[j]):
                W=[{y for y in Y if ap({x,z,y})} for x,z in zip(L[i],T)]
                if all(W):
                    assert all(len(w)==1 for w in W) and W[0]==W[1]==W[2]
                    bad.append((i,j))
        assert len(set().union(*bad))==2*len(bad)
        assert best==2*s-len(bad)
    if best>2*s-2*d and d:
        excess[best-2*s+2*d]+=1
def exhaustive(n):
    ts=[sum(1<<x for x in T) for T in ap(set(range(n)))]
    free=[all(m&t!=t for t in ts) for m in range(1<<n)]
    for u in range(1,1<<n):
        if u.bit_count()%3:continue
        U={x for x in range(n) if (u>>x)&1}
        L=ap(U)
        if len(L)*3!=len(U) or set().union(*L)!=U:continue
        old=[]
        a=u
        while True:
            if free[a]:old.append(a)
            if not a:break
            a=(a-1)&u
        old.sort(key=int.bit_count,reverse=True)
        v=((1<<n)-1)^u
        y=v
        while y:
            if free[y]:
                best=next(a.bit_count() for a in old if free[a|y])
                audit(L,{x for x in range(n) if y>>x&1},best)
            y=(y-1)&v
    print(n,sum(counts.values()),counts,excess,flush=True)
counts=Counter()
excess=Counter()
if __name__=='__main__':
    for n in range(4,15):exhaustive(n)
    L=[(-8,1,10),(2,5,8)]
    assert not defect(matrix(L,{0}),2)
    audit(L,{0},max(len(A) for i in range(7) for A in combinations(sum(L,()),i) if not ap(set(A)|{0})))
    print("explicit pairing verified")
