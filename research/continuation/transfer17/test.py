from itertools import combinations,product
from functools import cache
from collections import Counter
assert __debug__
counts=Counter()
def aps(n,k):
    return [frozenset(range(x,x+k*d,d)) for d in range(1,(n-1)//(k-1)+1) for x in range(n-(k-1)*d)]
def subsets(S):
    for n in range(len(S)+1):
        for t in combinations(S,n):
            yield frozenset(t)
def match(edges):
    adj={}
    for x,y in edges:adj.setdefault(x,set()).add(y)
    mate={}
    def add(x,seen):
        for y in adj[x]-seen:
            if y in seen:continue
            seen.add(y)
            if y not in mate or add(mate[y],seen):
                mate[y]=x
                return True
        return False
    return sum(add(x,set()) for x in adj)
def scan(n,k):
    N=frozenset(range(n))
    E=aps(n,k)
    @cache
    def rank(S):
        for e in E:
            if e<=S:return max(rank(S-{x}) for x in e)
        return len(S)
    rows=[frozenset(range(i,n,k)) for i in range(k)]
    R=rank(N)
    if n==8 and k==3:assert R==4
    for U in subsets(N):
        if not U or len(U)%k:continue
        L=[e for e in E if e<=U]
        if len(L)*k!=len(U) or frozenset().union(*L)!=U:continue
        h=k-1
        slack=R-h*len(L)
        assert slack>=0
        counts['induced']+=1
        for i,I in enumerate(rows):
            t=sum(e<=I for e in L)
            internal=[e for e in L if not e&I]
            for removed in product(*internal):
                V=U-I-set(removed)
                assert len(V)==h*(len(L)-t) and rank(V)==len(V)
                W=[(x,e-{x}) for e in E if len(e&I)==1 for x in e&I if e-{x}<=V]
                for S in subsets(V):
                    H=I-{x for x,T in W if T.isdisjoint(S)}
                    assert h*t<=rank(H)<=h*t+slack+len(S)
                    counts['rank']+=1
                for j,J in enumerate(rows):
                    if j==i:continue
                    links={(x,y) for x,T in W for y in T&J}
                    for A in subsets(I):
                        if len(A)<=h*t+slack or rank(A)<len(A):continue
                        assert match([(x,y) for x,y in links if x in A])>=len(A)-h*t-slack
                        counts['pair']+=1
                    if n%k==0 and n<=10:
                        b=len(I)
                        r=rank(I)
                        val=match([((x,l),(y,z)) for x,y in links if x not in U for l in range(r) for z in range(b)])
                        assert val==min(b*len(S)+r*len({x for x,T in W if x not in U and not T&S}) for S in subsets(J&V))
                        counts['flow identity']+=1
for k in (3,5):
    for n in range(k,14):scan(n,k)
print(counts,flush=True)
for offsets,n in [([0],8),([0,22,65],84)]:
    E=aps(n,3)
    def triples(A):
        return [e for e in E if e<=A]
    labels=[frozenset(o+x for x in t) for o in offsets for t in [(0,3,6),(1,4,7)]]
    U=frozenset().union(*labels)
    assert set(triples(U))==set(labels)
    inserted=frozenset(o+x for o in offsets for x in [2,5])
    assert not U&inserted
    if n==84:
        assert not triples({21*d+x for d in [0,1,3] for x in [0,1,3,4,9]})
        assert len({sum(x%3==i for x in U) for i in range(3)})==1
    trials=0
    for removed in product(*labels):
        A=(U-set(removed))|inserted
        edges=triples(A)
        assert all(len(e&inserted)==1 and len({x%3 for x in e})==3 for e in edges)
        for i,j in combinations(range(3),2):
            links={(x,y) for e in edges for x in e for y in e if x%3==i and y%3==j}
            assert match(links)==2*len(offsets)
        trials+=1
    print(n,trials,'perfect in each pair')
