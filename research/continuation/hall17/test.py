from itertools import product,combinations
from collections import Counter
from functools import lru_cache
assert __debug__
counts=Counter()
@lru_cache(None)
def edges(n,k):
    return [tuple(i+j*d for j in range(k)) for d in range(1,(n-1)//(k-1)+1) for i in range(n-d*(k-1))]
def matching(pairs):
    adj={}
    for x,y in pairs:adj.setdefault(x,set()).add(y)
    mate={}
    def add(x,visited):
        for y in adj[x]:
            if y in visited:continue
            visited.add(y)
            if y not in mate or add(mate[y],visited):
                mate[y]=x;return True
        return False
    return sum(add(x,set()) for x in adj)
def conflicts(a,b,E):
    L=[[(x,x)] for x in a&b]
    for F in E:
        opt=[[i for i,S in enumerate((a,b)) if x in S] for x in F]
        for side in product(*opt):
            assert len(set(side))==2
            L.append([(x,y) for x,i in zip(F,side) for y,j in zip(F,side) if i==0 and j==1])
    return L
for k in (3,4):
    n=7;E=edges(n,k)
    sets=[frozenset(i for i in range(n) if b>>i&1) for b in range(1<<n)]
    free=[S for S in sets if not any(S.issuperset(F) for F in E)]
    best={S:max((X for X in free if X<=S),key=len) for S in sets}
    for a,b in product(free,repeat=2):
        L=conflicts(a,b,E)
        target=best[a|b]
        left=target&a;right=target-left
        selected=[next((x,y) for x,y in row if x not in left or y not in right) for row in L]
        size=len(a)+len(b)
        assert matching(selected)==size-len(target)
        counts['union identities']+=1
        for p in (0,-1):
            nu=matching([row[p] for row in L])
            assert abs(len(a)-len(b))<=size-2*nu<=2*len(best[sets[-1]])-size
            counts['designations']+=1
        if len(L)<=4:
            assert min(matching(P) for P in product(*L))==size-len(target)
            counts['full minimizations']+=1
# All induced triple matchings at lengths 4,8,12,16 including crossings.
for n in (4,8,12,16):
    E=edges(n,3);G=edges(n//4,3)
    R=max(b.bit_count() for b in range(1<<(n//4)) if all(not all(b>>v&1 for v in e) for e in G))
    for b in range(1,1<<n):
        A={i for i in range(n) if b>>i&1}
        labels=[F for F in E if A.issuperset(F)]
        if len(set().union(*labels))!=len(A) or 3*len(labels)!=len(A):continue
        whole=[F for F in labels if (F[1]-F[0])%4==0]
        for omit in product(*whole):
            rows=[{x//4 for x in A-set(omit) if x%4==j} for j in range(4)]
            nu=sum(matching([L[0] for L in conflicts(rows[i],rows[i+2],G)]) for i in (0,1))
            assert 2*len(labels)+len(labels)-len(whole)-nu<=2*R
            counts['four rows']+=1
# Verify separated tags and exact marginals with small test blocks.
for J in (4,8,12,24,48):
    B=12*J;n=16*B*J**3
    T=[4*B*(4*J**2*j+j*j)+j for j in range(J)]
    assert T[-1]+B<=n
    for x,y,z in product(T,repeat=3):
        if x!=y or y!=z:
            assert abs(x+z-2*y)>=8*B
            counts['tag triples']+=1
    S=[0,4,8,17,21,25]
    U=[t+x for t in T for x in S]
    assert sum(2*y-x in set(U) for x,y in combinations(U,2))==2*J
    for q in range(1,J+1):
        if J%q==0:
            assert all(sum(x%q==j for x in U)*q==len(U) for j in range(q))
    for i in (0,1):
        a={x//4 for x in U if x%4==i};b={x//4 for x in U if x%4==i+2}
        assert not a&b
        assert all(2*y-x not in a|b and 2*x-y not in a|b and ((x+y)%2 or (x+y)//2 not in a|b) for x,y in product(a,b))
print(counts)
# Check the stronger inequalities before deletions on all induced partial
# matchings (including isolates) in a six-point target, with two designations.
from fractions import Fraction as Q
for k in (3,4):
    n=6; E=edges(n,k)
    sets=[frozenset(i for i in range(n) if b>>i&1) for b in range(1<<n)]
    labels={s:[frozenset(f) for f in E if s.issuperset(f)] for s in sets}
    rows=[s for s in sets if k*len(labels[s])==len(set().union(*labels[s]))]
    free=[s for s in sets if not labels[s]]
    R=max(map(len,free))
    for a,b in product(rows,repeat=2):
        pairs=[[(x,x)] for x in a&b]
        for F in E:
            for side in product(*[[i for i,S in enumerate((a,b)) if x in S] for x in F]):
                if len(set(side))==2:
                    pairs.append([(x,y) for x,i in zip(F,side) for y,j in zip(F,side) if i==0 and j==1])
        for idx in (0,-1):
            N={x:set() for x in a}
            for p in pairs:
                x,y=p[idx];N[x].add(y)
            slack=R-len(b)+len(labels[b])
            for S in free:
                if S<=a:
                    ns=set().union(*(N[x] for x in S))
                    assert len(ns)-sum(bool(f&ns) for f in labels[b])>=len(S)-slack
                    counts['expansion']+=1
            q=sum(Q(1,k**len(t)) for t in N.values() if sum(bool(f&t) for f in labels[b])==len(t))
            assert Q(k-1,k)*q<=slack
            counts['local']+=1
print('additional expansion and local checks',counts['expansion'],counts['local'])
