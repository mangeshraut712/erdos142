from itertools import combinations
from collections import Counter
from functools import lru_cache
assert __debug__
stats=Counter()
@lru_cache(None)
def rank(n):
    F=[7<<x for x in range(n-2)]+[sum(1<<(x+j*d) for j in range(3)) for d in range(2,n) for x in range(n-2*d)]
    return max(b.bit_count() for b in range(1<<n) if all(b&f!=f for f in F))
def free(Y):
    return len(Y)==len(set(Y)) and not any(x+z==2*y for x,y,z in combinations(sorted(Y),3))
def evaluate(labels,n,a):
    X=sum(labels,())
    s=len(labels); V=range(len(X))
    Y=[(x-(x%2)*a)//2 for x in X]
    assert max(Y)-min(Y)<(n+abs(a)+1)//2
    pairs=[(x,y) for x,y in combinations(V,2) if Y[x]==Y[y]]
    mixed=[F for F in combinations(V,3) if len(set(X[v]%2 for v in F))>1 and len({Y[v] for v in F})==3 and not free([Y[v] for v in F])]
    for F in mixed:
        x,y,z=sorted(F,key=lambda j:Y[j])
        assert abs(X[x]-2*X[y]+X[z]) in (abs(a),2*abs(a))
    A=len(mixed); C=len(pairs)
    L={v:0 for v in V if all(v not in p for p in pairs)}
    for F in mixed:
        for v in F:
            if v in L and all(X[u]%2!=X[v]%2 for u in F if u!=v):L[v]+=1
    U=sum(t<=2 for t in L.values())
    assert 3*U+4*C+A>=9*s
    R=rank((n+abs(a)+1)//2)
    assert 27*R>=54*s-12*C-8*A
    assert U*U<=18*(R-s)*(3*U+2*A)
    core=set(range(s)); conflicts=pairs+mixed
    kept=[]
    while True:
        for j in sorted(core):
            incident=[F for F in conflicts if any(v//3==j for v in F)]
            w=next((v for v in range(3*j,3*j+3) if all(v in F for F in incident)),None)
            if w is None:continue
            core.remove(j); kept.extend(v for v in range(3*j,3*j+3) if v!=w)
            conflicts=[F for F in conflicts if w not in F]
            break
        else:break
    c=len(core)
    while core:
        component={min(core)}
        while True:
            adj=component.union(*(set(v//3 for v in F) for F in conflicts if any(v//3 in component for v in F)))
            if adj==component:break
            component=adj
        core-=component
        side=max(([j for j in component if X[3*j]%2==r] for r in (0,1)),key=len)
        kept.extend(3*j+t for j in side for t in (0,1))
    assert free([Y[j] for j in kept]) and 2*s-c<=len(kept)<=R
    stats['folds']+=1;stats['empty core']+=c==0;stats['full core']+=c==s
    return c,A,C,U
N=32
edges=[(x,x+d,x+2*d) for d in range(1,N) for x in range(N-2*d)]
masks=[sum(1<<x for x in F) for F in edges]
best=None; full=None
def dfs(b,labels,j):
    global best,full
    if labels:
        stats['families']+=1
        data=[evaluate(labels,N,a) for a in (-3,-1,1,3)]
        s=len(labels)
        if min(t[0] for t in data)==s and len({v-u for u,v,w in labels})>1:
            if full is None or s>len(full[0]):full=(labels,data)
        a=s
        best=max(best or (0,), (a,labels))
    for k in range(j,len(edges)):
        x,y,z=edges[k];f=masks[k]
        if (y-x)%2 or b&f:continue
        if any(g&f and f!=g and (b|f)&g==g for g in masks):continue
        dfs(b|f,labels+[edges[k]],k+1)
dfs(0,[],0)
print(stats,'max edges',best[0],'all shifts blocked',full)
# Recheck both old all-shift obstruction motifs, with step scale 2; after
# scaling by 2 the even-side fold has no mixed conflict.
for a,b in [(8,7),(5,4)]:
    period=a*9
    shifts=[100*period*3**j+j for j in range(period)]
    triples=[tuple(2*(t+i) for i in F) for t in shifts for F in [(0,9,18),(12,13,14)]]
    def outs(x,d,r):
        z=(b*x-a*x-r)//(a*d)
        return {x+z*d,x+(z+1)*d}
    for r in range(period):
        assert any(outs(t+13,1,r)&outs(t+9,9,r) for t in shifts)
    vv={x for F in triples for x in F}
    assert len(vv)==3*len(triples) and sum(2*y-x in vv for x,y in combinations(sorted(vv),2))==len(triples)
    points=[x//2 for F in triples for x in F[:2]]
    assert len(set(points))==len(points) and all(2*y-x not in set(points) for x,y in combinations(sorted(points),2))
    print('old obstruction resolved for scaled example',a,b,len(points))
# Direct checks of the general-k conflict counts and rank estimates.
for k,n in [(4,24),(5,24)]:
    def isap(l):
        b=sorted(l)
        return len(set(l))==k and all(x+z==2*y for x,y,z in zip(b,b[1:],b[2:]))
    @lru_cache(None)
    def rankk(m):
        edges=[sum(1<<v for v in f) for f in combinations(range(m),k) if isap(f)]
        return max(b.bit_count() for b in range(1<<m) if all(b&f!=f for f in edges))
    labels=[tuple(x+i*d for i in range(k)) for d in range(2,n,2) for x in range(n-(k-1)*d)]
    total=0
    for F,G in combinations(labels,2):
        X=F+G
        if len(set(X))!=2*k or sum(isap(f) for f in combinations(X,k))!=2:continue
        for a in (-3,-1,1,3):
            Y={x:(x-x%2*a)//2 for x in X}
            hit={x for x in X if list(Y.values()).count(Y[x])>1}
            C=len(hit)//2
            bad=[f for f in combinations(X,k) if f not in (F,G) and isap([Y[x] for x in f])]
            A=len(bad)
            U=sum(sum(x in f and all(v==x or v%2!=x%2 for v in f) for f in bad)<=2 for x in X if x not in hit)
            R=rankk((n+abs(a)+1)//2);h=k-1
            assert 3*U+4*C+A>=6*k
            assert U*U<=(2*R-2*h)*k*k*(k*U+h*(h-1)*A)
            assert (2*h-R)*k**k<=C*h*h*k**(k-2)+A*h**k
            total+=1
    print('k',k,'two-label folds',total)
