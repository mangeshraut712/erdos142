"""Small directed graphs for the BM.2 construction. All capacities are integral."""
from verify import *
import networkx as nx
from itertools import permutations
def ordinary(A):
    return [(x,y,z) for x,y,z in combinations(sorted(A),3) if x+z==2*y]
def maxima(n):
    for j in range(n,0,-1):
        ans=[frozenset(X) for X in combinations(range(n),j) if not ordinary(X)]
        if ans:return ans
def projection(A,B,Y):
    C=A&B;L=A-B;R=B-A
    E=set()
    for e in ordinary(A|B):
        pairs=[(a,b) for a in e if a in L for b in e if b in R and (a not in Y or b not in Y)]
        assert pairs
        E.add(min(pairs))
    M=next(dict(zip(p,sorted(R))) for p in permutations(sorted(L)) if all((a,b) in E for a,b in zip(p,sorted(R))))
    assert all((t in Y)!=(r in Y) for t,r in M.items())
    return E,M
def verify(A,B,Y,n,H,s):
    E,M=projection(A,B,Y)
    C=A&B;L=A-B;R=B-A
    U=A|B
    F=sorted(set((h,tuple(sorted(set(w)))) for h in H for w in words(U,2*n,3,h)))
    @lru_cache(None)
    def cover(rows):
        if not rows:return ()
        return min(((r,)+cover(tuple(i for i in rows if r not in options[i])) for r in sorted(options[rows[0]])),key=len)
    options=resources(F)
    price,J,paid=min((s*(len(H)-j)+len(pay),J,pay) for j in range(len(H)+1)
          for J in combinations(H,j) for pay in [cover(tuple(i for i,(h,w) in enumerate(F) if h in J and set(w)<=Y))])
    G=nx.DiGraph()
    a='src';b='end';big=len(H)*s+1
    G.add_nodes_from([a,b,*R])
    for l,r in E:
        if r!=M[l]:G.add_edge(r,M[l],capacity=big)
    for i,(h,w) in enumerate(F):
        if h not in J:continue
        if set(w)<=Y:
            name=next(p for p in paid if p in options[i]);x=a;y=b
        else:
            name=('unused',i)
            z=next(z for z in w if z not in Y)
            assert z not in C
            x,y=(z,b) if z in R else (a,M[z])
        G.add_edge(x,(name,0),capacity=big)
        G.add_edge((name,0),(name,1),capacity=1)
        G.add_edge((name,1),y,capacity=big)
    val,(src,dst)=nx.minimum_cut(G,a,b,capacity='capacity')
    assert val==len(paid)
    Z=C|frozenset(r if r in src else l for l,r in M.items())
    assert not ordinary(Z) and len(Z)==len(A)
    assert all(any((p,0) in src and (p,1) in dst and p in options[i] for p in paid) for i,(h,w) in enumerate(F) if h in J and set(w)<=Z)
    stats['cuts']+=1
    return price
for n in range(4,14):
    sets=maxima(n)
    for A,B in combinations(sets,2):
        if len(A-B)>4:continue
        for Y in sets:
            if A&B<=Y<=A|B:verify(A,B,Y,n,[1,3,5],1)
C=frozenset([0,1,6,13,14,17])
A=C|{4,16};B=C|{5,8};Y=C|{5,16}
assert [verify(A,B,Z,18,[3,9,15],2) for Z in (A,B,Y)]==[6,6,5]
print(stats)
