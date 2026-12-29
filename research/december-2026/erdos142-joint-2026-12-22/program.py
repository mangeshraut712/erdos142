"""Integer representations. Graph edges are singleton or pair bitmasks in B."""
from search import sites
from itertools import combinations,product

def masks(A):
    U=A
    while True:
        yield A
        if not A:return
        A=(A-1)&U

def projected(E,B,X):
    return tuple(sorted({e&B for e in E if e&(B|X)==e}))

def choose(Q):
    # All pair selections, retaining singleton demands. Remove duplicates.
    graph=set()
    for a in product(*(tuple(sum(1<<j for j in t) for t in combinations(sites(q),min(q.bit_count(),2))) for q in Q)):
        G=tuple(sorted(set(a)))
        if G not in graph:
            graph.add(G)
            yield G

def double(B,G):
    forced=sum(set(g for g in G if g.bit_count()==1))
    if forced:
        u,P,K,w=double(B^forced,[g for g in G if not g&forced])
        vals={g:w.get(g,2 if g.bit_count()==1 else 0) for g in G}
        return u+2*forced.bit_count(),P|forced,K,vals
    V=list(sites(B))
    A={x:set() for x in V}
    for g in G:
        assert 0<g.bit_count()<=2 and g&B==g
        for x in sites(g):
            A[x].add(next(sites((g^(1<<x)) or g)))
    mat={}
    def aug(x,seen):
        for y in sorted(A[x]):
            if y in seen:continue
            seen.add(y)
            if y not in mat or aug(mat[y],seen):
                mat[y]=x
                return True
        return False
    for x in V:aug(x,set())
    left=set(V)-set(mat.values());right=set()
    stack=list(left)
    while stack:
        x=stack.pop()
        for y in A[x]:
            if y in right:continue
            right.add(y)
            assert y in mat
            if mat[y] not in left:left.add(mat[y]);stack.append(mat[y])
    y={x:int(x not in left)+int(x in right) for x in V}
    w=dict.fromkeys(G,0)
    for j,i in mat.items():w[1<<i|1<<j]+=1
    assert sum(y.values())==sum(w.values())==len(mat)
    assert all(sum(y[i] for i in sites(g))>=2 for g in G)
    assert all(sum(v for g,v in w.items() if g>>i&1)<=2 for i in V)
    P=sum(1<<i for i,v in y.items() if v==2)
    K=sum(1<<i for i,v in y.items() if v==1)
    assert all(g&P or (g&K==g and g.bit_count()==2) for g in G)
    assert all(sum(w[g] for g in G if g>>i&1 and g&K==g)==2 for i in sites(K))
    return len(mat),P,K,w

def oc(B,G):
    for s in range(B.bit_count()+1):
        for rem in combinations(sites(B),s):
            M=B^sum(1<<i for i in rem)
            col={}
            for v in sites(M):
                if v in col:continue
                col[v]=0;Q=[v]
                for x in Q:
                    for g in G:
                        if g>>x&1 and g&M==g:
                            w=next(sites(g^(1<<x)))
                            if w not in col:col[w]=1-col[x];Q.append(w)
            if all(len({col[i] for i in sites(g)})==2 for g in G if g&M==g):return s
    raise AssertionError

def covers(Y,G):
    return all(g&Y for g in G)

def lattice(B,G):
    return min((d.bit_count(),d) for d in masks(B) if covers(d,G))

def arcs(K,F,w,z):
    idx={v:i for i,v in enumerate(sites(K))}
    # Literal 2*i means x is kept, 2*i+1 means it is deleted.
    for g in F:
        i,j=[idx[x] for x in sites(g)]
        for a,b in ((i,j),(j,i)):
            yield (2*a,2*b+1,0,g)
            if w[g]:yield (2*a+1,2*b,z[g],g)

def floyd(n,links,active=None):
    inf=10**8
    if active==None:active=list(range(n))
    d=[[0 if i==j else inf for j in range(n)] for i in range(n)]
    for a,b,v,g in links:
        if a in active and b in active:d[a][b]=min(d[a][b],v)
    for c in active:
        for a in active:
            if d[a][c]==inf:continue
            for b in active:d[a][b]=min(d[a][b],d[a][c]+d[c][b])
    return d
def consistent(d,M):
    return all(d[i][i^1]+d[i^1][i]>=M for i in range(0,len(d),2))
