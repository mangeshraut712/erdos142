"""FX. Compare forest payments and exact support cover on small BF systems."""
from collections import defaultdict, Counter
from functools import lru_cache
from itertools import combinations
from math import gcd, factorial
from odd_paths import maxima, pair, cover

def paths(B,q,k,n):
    graph=defaultdict(set)
    rows={}
    for h in range(q,2*n,2*q):
        T={2*x+i*h:x for x in B for i in (0,1) if 2*x+i*h<2*n}
        for x,y in combinations(sorted(T),2):
            d=y-x
            if d%2==0 or not all(x+j*d in T for j in range(k)):continue
            w=[T[x+j*d] for j in range(k)]
            assert len(set(w))==k
            e=[pair(a,b) for a,b in zip(w,w[1:])]
            for a,b in zip(e,e[1:]):
                graph[a].add(b)
                graph[b].add(a)
            row=frozenset([(h,u) for u in w]+[(0,pair(a,b)) for a,b in combinations(w,2)])
            assert frozenset(e) not in rows or rows[frozenset(e)]==row
            rows[frozenset(e)]=row
    seen=set()
    out=[]
    for first in graph:
        if first in seen or len(graph[first])!=1:continue
        order=[]
        p=first
        while True:
            order.append(p)
            seen.add(p)
            more=graph[p]-seen
            if not more:break
            p,=more
        seq=[]
        for i in range(len(order)-k+2):
            key=frozenset(order[i:i+k-1])
            if key in rows:seq.append(rows.pop(key))
        out.append(seq)
    assert not rows and len(seen)==len(graph)
    return out

def masks(seq,k):
    scope=defaultdict(int)
    for i,row in enumerate(seq):
        for r in row:scope[r]|=1<<i
    for mask in scope.values():
        span=mask.bit_length()-(mask&-mask).bit_length()+1
        assert span<=k or mask==1+(1<<(len(seq)-1))
    return scope

INF=10**8
def local(scope,prices,n):
    dp={0:0}
    for r,m in sorted(scope.items(),key=lambda item:item[1]&-item[1]):
        start=m&-m
        new={}
        for mask,value in dp.items():
            if mask&(start-1)!=start-1:continue
            for bit,c in enumerate(prices.get(r,(0,1))):
                key=mask|m if bit else mask
                new[key]=min(new.get(key,INF),value+c)
        dp=new
    return dp.get((1<<n)-1,INF)

def solve(ps,scopes,tree,links,free=None):
    visited=set()
    def walk(i,parent):
        assert i not in visited
        visited.add(i)
        prices={free[1]:(0,0)} if free and free[0]==i else {}
        for r in tree[i]:
            if r==parent:continue
            costs=[0,1]
            for j in links[r]:
                if j==i:continue
                sub=walk(j,r)
                for b in (0,1):costs[b]+=sub[b]
            prices[r]=costs
        if parent is None:return local(scopes[i],prices,len(ps[i]))
        return tuple(local(scopes[i],dict(prices)|{parent:(b*INF,(1-b)*INF)},len(ps[i])) for b in (0,1))
    return sum(walk(i,None) for i in range(len(ps)) if i not in visited)

def adaptive(ps,scopes,occ,base):
    comp=list(range(len(ps)))
    tree=defaultdict(list)
    links={}
    value=base
    while True:
        best=[]
        for r in sorted(occ):
            if r in links or len(occ[r])<=len(best):continue
            found={}
            for i in occ[r]:
                if comp[i] in found:continue
                if solve(ps,scopes,tree,links,(i,r))<value:
                    found[comp[i]]=i
            if len(found)>len(best):
                best=list(found.values())
                chosen=r
        if len(best)<2:return value
        colors={comp[i] for i in best}
        comp=[min(colors) if v in colors else v for v in comp]
        links[chosen]=best
        for i in best:tree[i].append(chosen)
        value-=len(best)-1
        assert solve(ps,scopes,tree,links)==value

def bundles(ps,k):
    # Recompute the private optimum after each batch of at most two purchases.
    spent=0
    while True:
        scopes=[masks(p,k) for p in ps]
        values=[local(s,{},len(p)) for s,p in zip(scopes,ps)]
        pool=sorted(set().union(*scopes))
        best=0
        for size in (1,2):
            for batch in combinations(pool,size):
                gain=-size
                for p,s,b in zip(ps,scopes,values):
                    if any(r in s for r in batch):
                        gain+=b-local(s,{r:(0,0) for r in batch},len(p))
                if gain>best:best=gain;chosen=batch
        if not best:return spent+sum(values)
        spent+=len(chosen)
        ps=[[w for w in p if w.isdisjoint(chosen)] for p in ps]

def test(ps,k,c):
    if not ps:return
    c['cases']+=1
    scopes=[masks(p,k) for p in ps]
    exact=cover(frozenset(row for p in ps for row in p))
    base=sum(local(s,{},len(p)) for s,p in zip(scopes,ps))
    assert base==sum(cover(frozenset(p)) for p in ps)
    occ=defaultdict(list)
    for i,s in enumerate(scopes):
        for r in s:occ[r].append(i)
    comp=list(range(len(ps)))
    tree=defaultdict(list)
    cut=[]
    for r,ids in sorted(occ.items(),key=lambda t:(-len(t[1]),t[0])):
        if len(ids)<2:continue
        colors={comp[i] for i in ids}
        if len(colors)<len(ids):
            cut.append(r)
            continue
        comp=[min(colors) if v in colors else v for v in comp]
        for i in ids:tree[i].append(r)
    forest=solve(ps,scopes,tree,occ)
    private=set(cut)
    duplicate=cover(frozenset(frozenset((i if r in private else -1,r) for r in row)
                              for i,p in enumerate(ps) for row in p))
    assert exact<=forest==duplicate<=base
    assert forest-exact<=sum(len(occ[r])-1 for r in cut)
    active=adaptive(ps,scopes,occ,base)
    assert exact<=active<=base
    joint=bundles(ps,k) if active!=exact else None
    if joint is not None:assert exact<=joint<=base
    c['rescued']+=joint==exact
    c['adaptive_exact']+=active==exact
    c['adaptive_gap']=max(c['adaptive_gap'],active-exact)
    c['adaptive_saved']+=base-active
    c['combined_exact']+=min(active,forest)==exact
    c['saved']+=base-forest
    c['exact']+=forest==exact
    c['strict']+=forest<base
    c['cyclic']+=bool(cut)
    c['max_gap']=max(c['max_gap'],forest-exact)
    cover.cache_clear()

if __name__=='__main__':
    for k in range(3,7):
        c=Counter()
        for n in range(k,16):
            for A in maxima(n,k):
                for q in range(3,n+1,2):
                    if gcd(q,factorial(k-1))!=1:continue
                    for order in [A,A[::-1]]:
                        B=set({x%q:x for x in order}.values())
                        test(paths(B,q,k,n),k,c)
        print(k,dict(c),flush=True)

    for k,n,A in [(4,18,(0,1,2,4,7,8,9,11,14,15,16)),
                  (5,20,tuple(x for x in range(20) if x%5!=4)),
                  (6,20,tuple(x for x in range(20) if x%5!=4 or x==19))]:
        assert A in maxima(n,k)
        B=tuple(sorted({x%(n-1):x for x in A[::-1]}.values()))
        assert len(A)-len(B)==int(k==6)
        ps=paths(B,n-1,k,n)
        c=Counter()
        test(ps,k,c)
        print('removed',len(A)-len(B),'k,n',k,n,'optimum',cover(frozenset(w for p in ps for w in p)),
              'adaptive gap',c['adaptive_gap'],'joint cost',bundles(ps,k))
