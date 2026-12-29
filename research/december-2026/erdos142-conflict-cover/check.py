from itertools import combinations, product, permutations
from functools import lru_cache
from collections import Counter
stats=Counter()
def subsets(S):
    return (set(t) for j in range(len(S)+1) for t in combinations(sorted(S),j))
def aps(A):return [set(t) for t in combinations(sorted(A),3) if sum(t)==3*t[1]]
def rows(A,n,H):
    ret=set()
    for h in H:
        target={2*x:x for x in A}|{2*x+h:x for x in A if 2*x+h<2*n}
        for a,b in combinations(sorted(target),2):
            if (b-a)%2 and 2*b-a in target:
                ret.add((h,tuple(sorted({target[x] for x in (a,b,2*b-a)}))))
    return sorted(ret)
def options(row):
    h,T=row
    return frozenset([('s',h,x) for x in T]+[('p',x,y) for x,y in combinations(T,2)])
def cover(F):
    @lru_cache(None)
    def rec(S):
        if not S:return ()
        return min(((r,)+rec(frozenset(e for e in S if r not in e)) for r in min(S,key=len)),key=len)
    return rec(frozenset(F))
def test(A,B,n,H,s):
    U=A|B; C=A&B; L=A-B; R=B-A
    F=rows(U,n,H)
    payments=[options(e) for e in F]
    feasible=[C|S for S in subsets(U-C) if len(S)==len(L) and not aps(C|S)]
    direct={}
    for Y in feasible:
        assert [e for e in F if set(e[1])<=Y]==rows(Y,n,H)
        direct[tuple(sorted(Y))]=min(s*(len(H)-len(J))+len(cover(payments[i] for i,(h,T) in enumerate(F) if h in J and set(T)<=Y)) for J in subsets(H))
    # Obstructions (375) directly from the family of genuine maxima.
    cores=[]
    for T in subsets(U-C):
        if all(T&Y for Y in feasible) and not any(Z<=T for Z in cores):cores.append(T)
    for w in product(*[sorted(set(T)-C) or [None] for h,T in F]):
        conds=[{i} for i,x in enumerate(w) if x is None]
        for Z in cores:
            for I in product(*[[i for i,x in enumerate(w) if x==z] for z in Z]):conds.append(set(I))
        val=len(cover(frozenset().union(*(payments[i] for i in I)) for I in conds))
        assert val==min(len(cover(payments[i] for i,x in enumerate(w) if x is None or x in Y)) for Y in feasible)
        stats['unprojected']+=1
    best=s*len(H)
    projections=[sorted(product(E&L,E&R)) for E in aps(U)]
    for edges in product(*projections):
        # Directed propagation starts at an omitted left site, ends at a right site.
        M=next(p for p in product(*[[r for l,r in edges if l==x] for x in sorted(L)]) if len(set(p))==len(L))
        arcs=list(zip(sorted(L),M))+[(r,l) for l,r in edges]
        reach={x:{x} for x in L}
        for _ in U:
            for x in L:
                for i,j in arcs:
                    if i in reach[x]:reach[x].add(j)
        switches=[Y for Y in feasible if not any(x in Y and y in Y for x,y in edges)]
        for l,r in product(L,R):
            perfect=any(all((x,y) in edges for x,y in zip(sorted(L-{l}),ys)) for ys in permutations(R-{r}))
            assert perfect==(r in reach[l])
            stats['matching checks']+=1
        for J in subsets(H):
            if not J:continue
            idx=[i for i,(h,T) in enumerate(F) if h in J]
            for w in product(*[sorted(set(F[i][1])-C) or [None] for i in idx]):
                witness=dict(zip(idx,w))
                Q=[payments[i] for i in idx if witness[i]==None]
                for i,j in product(idx,idx):
                    if witness[i] in L and witness[j] in R and witness[j] in reach[witness[i]]:
                        Q.append(payments[i]|payments[j])
                        stats['conflict edges']+=1
                exact=len(cover(Q))
                brute=min(len(cover(payments[i] for i in idx if witness[i]==None or witness[i] in Y)) for Y in switches)
                assert exact==brute
                best=min(best,s*(len(H)-len(J))+exact)
                stats['instances']+=1
    assert best==min(direct.values())
    stats['parent pairs']+=1
    if best<min(direct[tuple(sorted(Y))] for Y in [A,B]):stats['strict']+=1
    return best
for n in range(4,11):
    sets=[S for S in subsets(range(n)) if not aps(S)]
    g=max(map(len,sets))
    for A,B in combinations([S for S in sets if len(S)==g],2):
        if len(A-B)==1 or (len(A-B)==2 and len(aps(A|B))<=5 and len(rows(A|B,n,[1,3]))<=12):test(A,B,n,[1,3],1)
        elif len(A-B)==2 and len(aps(A|B))<=5 and len(rows(A|B,n,[3]))<=9:test(A,B,n,[3],1)
print(stats)
# BM.3. Check the genuine parent ranks and construct one fixed conflict certificate.
C={0,1,6,13,14,17}
A=C|{4,16}; B=C|{5,8}; Y=C|{5,16}; U=A|B
assert not any(aps(t)==[] for t in combinations(range(18),9))
assert all(not aps(t) for t in (A,B,Y))
F=rows(U,18,[9,15])
M={4:{5},16:{5,8}}
W=[next(iter(set(T)-Y),next(iter(set(T)-C),None)) for h,T in F]
Q=[options(F[i]) for i,x in enumerate(W) if x is None]
Q.extend(options(F[i])|options(F[j]) for i,x in enumerate(W) for j,y in enumerate(W) if x in M and y in M[x])
assert len(cover(Q))==3
assert all(any(r in e for r in [('s',9,5),('s',15,1),('p',6,13)]) for e in Q)
costs=[min(2*(3-len(J))+len(cover(options(e) for e in rows(T,18,J))) for J in subsets([3,9,15])) for T in [A,B,Y]]
print('BM.3',costs,len(Q),'conditions',len(cover(Q)),'payments plus cap 2')
assert costs==[6,6,5]
from math import gcd
def packing(S):
    return 0 if not S else max(packing(S[1:]),1+packing([x for x in S[1:] if gcd(x,S[0])==1]))
D=[min(k,3+packing([x for x in range(1,k,2) if 3*x>k])) for k in range(3,18)]
assert D==[3,4,4,5,5,6,5,6,6,7,7,8,7,7,7]
print('D values',D)
assert all(T in rows({0,1,3,4,5,6},7,[1,3,7]) for T in [(1,(0,1,3)),(3,(0,1,5)),(7,(0,1,6))])
