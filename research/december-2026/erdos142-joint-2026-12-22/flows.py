"""Keep full progression labels in the joint test. H scales capacities to integers."""
from collections import Counter,deque
from fractions import Fraction as Q
from math import log
from program import sites, covers, double, masks, lattice, floyd, arcs, consistent
from paths import separate, regions
from check import allF,sub,from_pts

def network(B,G,w,c):
    s,t=-2,-1
    N=2*B.bit_length()
    M=10+2*(sum(w.values())+sum(c.values()))
    C=Counter()
    for g in G:
        if g.bit_count()==1:
            i=next(sites(g))
            C[s,2*i+1]+=M
            C[2*i,t]+=M
        else:
            i,j=sites(g)
            for l,r in ((i,j),(j,i)):
                C[2*l,2*r+1]+=M
                C[2*l+1,2*r]+=w[g]
    for i in sites(B):
        C[s,2*i]+=c[i]
        C[2*i+1,t]+=c[i]
    R=C.copy();F=0
    while True:
        q=deque([s]);prev={s:s}
        while q and t not in prev:
            a=q.popleft()
            for b in range(-1,N):
                if b not in prev and R[a,b]>0:
                    q.append(b)
                    prev[b]=a
        if t not in prev:break
        b=t;path=[]
        while b!=s:
            path.append((prev[b],b));b=prev[b]
        d=min(R[h] for h in path)
        for a,b in path:
            R[a,b]-=d;R[b,a]+=d
        F+=d
    assert F<M and F==sum(p for (a,b),p in C.items() if a in prev and b not in prev)
    return F,{i:1+int(2*i+1 in prev)-int(2*i in prev) for i in sites(B)}

cache={}
def pathcost(K,F,w,H):
    # paths.py stores twice each objective coefficient.
    wt={g:Q(2*w[g],H) for g in F}
    key=(K,tuple(sorted(wt.items())))
    if key not in cache:
        z,Z,_=separate(K,F,wt)
        assert consistent(floyd(2*K.bit_count(),list(arcs(K,F,wt,z))),1)
        D=regions(K,F,wt,z,Z,balanced=False)
        cache[key]=(Z,D)
    return cache[key]

summary=Counter()
def validate(B,X,H,rank,edges,pairs,L=0,Y=(),T=()):
    # Y erases soft pair prices and T erases whole unary prices.
    orig=[f for f in pairs if f&B==f]
    e=len(orig)
    c={i:H-sum(1 for f in orig if pairs[f]>>i&1) for i in sites(B)}
    assert min(c.values(),default=0)>=0
    erased=len(Y)+sum(c[i] for i in T)
    for i in T:c[i]=0
    G=sorted(set(g for f,g in pairs.items() if not f&L))
    w=Counter(pairs[f] for f in orig if not f&L and f not in Y)
    cost,y=network(B,G,w,c)
    def charge(y):
        return sum(c[i]*y[i] for i in y)+sum(w[g]*(sum(y[i] for i in sites(g))-2) for g in G if g.bit_count()==2)
    assert all(sum(y[i] for i in sites(g))>=2 for g in G)
    assert cost==charge(y)
    if B.bit_count()<=5:
        from itertools import product
        assert cost==min(charge(t) for vals in product((0,1,2),repeat=B.bit_count())
                         for t in [dict(zip(sites(B),vals))]
                         if all(sum(t[i] for i in sites(g))>=2 for g in G))
    P=from_pts(i for i in y if y[i]==2)
    K=from_pts(i for i in y if y[i]==1)
    F=[g for g in G if g&K==g]
    assert all(g&P or (g&K==g and g.bit_count()==2) for g in G)
    Z,D=pathcost(K,F,w,H)
    picked=P|D
    assert covers(picked,G)
    a=charge({i:2*((picked>>i)&1) for i in y})
    assert a<=2*cost+24*H*log(1+2*K.bit_count())*Z+1e-8
    S=(B|X)&~(L|picked)
    assert all(f&S!=f for f in edges)
    assert rank>=S.bit_count()
    assert 2*(H*(B.bit_count()+X.bit_count()-S.bit_count())-e)<=4*H*L.bit_count()+2*erased+a
    if not (L or Y or T):
        W,_,_,_=double(B,G)
        assert cost==H*W-2*e
        assert a==2*(H*picked.bit_count()-e)
        # Full path cost is independent of which minimum cut is taken.
        J=[g for g in G if g.bit_count()==2]
        Z0,_=pathcost(B,J,w,H)
        assert Z<=Z0
        val=lattice(B,G)[0]
        assert max(Q(cost,2*H),Z0)<=val-Q(e,H)
        assert val<=picked.bit_count()
        summary['original']+=1
        summary['both positive']+=int(cost>0 and Z>0)
        summary['positive on half sites']+=int(Z>0)
        summary['strict after cut']+=int(Z0>Z)
        summary['mixed']+=int(bool(X))
    else:summary['repairs']+=1


def exercise(n,k,H,B,X,E,rank):
    R=[f for f in E if f&(B|X)==f]
    used=set()
    degree={i:sum(f&B==f and (f>>i)&1 for f in R) for i in sites(B)}
    for key in (lambda i:i, lambda i:-i, lambda i:(-degree[i],i)):
        pairs={f:from_pts(sorted(sites(f&B),key=key)[:2]) for f in R}
        code=tuple(pairs.values())
        if code in used:continue
        used.add(code)
        validate(B,X,H,rank,E,pairs)
        if n<=8:
            for i in sites(B|X):
                validate(B,X,H,rank,E,pairs,L=1<<i)
            for i in sites(B):
                validate(B,X,H,rank,E,pairs,T=(i,))
            for f in R:
                if f&B==f:
                    validate(B,X,H,rank,E,pairs,Y=(f,))
            validate(B,X,H,rank,E,pairs,L=1<<next(sites(B)),Y=tuple(f for f in R if f&B==f)[::2],T=list(sites(B))[1::2])
if __name__=='__main__':
    for n in range(5,12):
        for k in (3,4,5):
            E=allF(n,k)
            cnt=[sum(b&f==f for f in E) for b in range(1<<n)]
            rank=max(b.bit_count() for b,v in enumerate(cnt) if not v)
            for H in (2,3,4,6):
                vals=[H*b.bit_count()-v for b,v in enumerate(cnt)]
                opt=max(vals)
                for B,t in enumerate(vals):
                    if t==opt:
                        for X in masks(((1<<n)-1)^B):
                            if not cnt[X]:exercise(n,k,H,B,X,E,rank)
        print('through',n,dict(summary),len(cache))

