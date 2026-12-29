from itertools import combinations
from functools import lru_cache
def cover(F):
 @lru_cache(None)
 def rec(S):
    if not S:return 0
    return 1+min(rec(frozenset(t for t in S if v not in t)) for v in min(S,key=len))
 return rec(frozenset(F))
def test(A,q):
 R={x%q:x for x in A}
 G={};same={}
 for x,z in combinations(sorted(A),2):
    if (x-z)%2==0:continue
    y=R.get((x+z)*pow(2,-1,q)%q)
    if y is None:continue
    a,b=sorted((tuple(sorted((x,y))),tuple(sorted((y,z)))),key=lambda p:(p[0]-p[1])%2)
    G[x,z]=b
    same[x,z]=a
 for v in set(same.values()):assert list(same.values()).count(v)<=2
 for v in G:
    S=[]
    while v in G and v not in S:S.append(v);v=G[v]
    if v in S:
        l=len(S)-S.index(v)
        assert ((2**l-1)*(v[1]-v[0]))%q==0 or ((2**l+1)*(v[1]-v[0]))%q==0
        if l%2:odd.add((q,l))
 F=[frozenset((v,G[v])) for v in G]
 full=[f|{s} for f,s in zip(F,same.values())]
 def matching(E):
    if not E:return 0
    return max(matching(E[1:]),1+matching([f for f in E if not f&E[0]]))
 def vc(E):
    if not E:return 0
    V=set.union(*(set(f) for f in E))
    for x in V:
        if sum(x in f for f in E)==1:
            y=next(iter(next(f for f in E if x in f)-{x}))
            return 1+vc([f for f in E if y not in f])
    return 1+min(vc([f for f in E if y not in f]) for y in E[0])
 assert vc(F)==cover(F)
 assert matching(F)<=vc(F)
 opts=[s for s in set(same.values()) if list(same.values()).count(s)==2]
 best=min(j+vc([f for f,v in zip(F,G) if same[v] not in P]) for j in range(len(opts)+1) for P in combinations(opts,j))
 assert best==cover(full)
 return len(G),cover(F),best
odd=set()
for q in [3,5,7]:
 total=0;best=(0,)
 for m in range(1<<q):
    A=[i+q*((m>>i)&1) for i in range(q)]
    a,b,c=test(A,q)
    if b>c:total+=1
    if b-c>best[0]:best=(b-c,A,a,b,c)
 print(q,total,best)
print(sorted(odd))
A=[0,1,2,3,4,5,6]
A=[x+14*3**x for x in A]
assert all(x+z!=2*y for x,y,z in combinations(A,3))
print('free',A,test(A,7))
