"""Compare compressed center bills with all active rows at each threshold pair."""
from itertools import combinations, product
from collections import defaultdict

def sweep(A,O,groups):
    from bisect import bisect_right
    grid=[[0]+[v+1 for v in A if v%2==p] for p in (0,1)]
    events=defaultdict(list)
    rad=defaultdict(dict)
    for (u,p),values in groups.items():
        rad[u][p]=min(values)
    def rect_terms(slots,center):
        bounds=[{0,len(g)} for g in grid]
        def split(p,v):
            bounds[p].add(bisect_right(grid[p],v))
        for u in slots:
            y,j=u
            split(y%2,y)
            for p,a in rad.get(u,{}).items():
                M=y+(2*j-1)*h
                split(p,M-a)
                split(p,M+a)
        def spans(S):
            v=sorted(S)
            return zip(v,v[1:])
        for (l,r),(b,c) in product(*map(spans,bounds)):
            t=(grid[0][l],grid[1][b])
            def marked(u):
                y,j=u
                M=y+(2*j-1)*h
                return any((y<t[y%2] and t[p]<=M-a) or
                           (y>=t[y%2] and t[p]>M+a) for p,a in rad.get(u,{}).items())
            val=any(map(marked,slots))
            if not center:
                x,z=[u[0] for u in slots]
                val=not val and (x<t[x%2])==(z<t[z%2])
            if val:
                events[l].append((b,c,1))
                events[r].append((b,c,-1))
    for u in rad:rect_terms([u],True)
    for e in O:rect_terms(e,False)
    n=len(grid[1])
    low=[0]*(4*n)
    lazy=low.copy()
    def add(b,c,d,i=1,l=0,r=n):
        if b>=r or c<=l:return
        if b<=l and r<=c:
            low[i]+=d
            lazy[i]+=d
            return
        mid=(l+r)//2
        add(b,c,d,2*i,l,mid)
        add(b,c,d,2*i+1,mid,r)
        low[i]=lazy[i]+min(low[2*i],low[2*i+1])
    best=float('inf')
    for i in range(len(grid[0])):
        for event in events[i]:add(*event)
        best=min(best,low[1])
    return best

def check(A,h):
    P=set()
    O=[]
    H=[]
    for x,z in combinations(A,2):
        for y in A:
            d=x+z-2*y
            i=int(d<0)
            if abs(d)==h:
                P.add((y,1-i))
                O.append(((x,i),(z,i)))
            if abs(d)==2*h:
                H.append(((x,i),(y,1-i),(z,i)))
    O=[e for e in O if not P.intersection(e)]
    H=[e for e in H if not P.intersection(e)]
    if not O or not H:return
    groups=defaultdict(list)
    for (x,i),u,(z,_) in H:
        groups[u,x%2].append((z-x)//2)
    def bill(t):
        bit=lambda v:int(v>=t[v%2])
        active={u for (x,i),u,(z,_) in H if bit(x)==bit(z)!=bit(u[0])}
        R=set()
        for (u,p),lengths in groups.items():
            y,j=u
            M=y+(2*j-1)*h
            a=min(lengths)
            if (not bit(y) and M-a>=t[p]) or (bit(y) and M+a<t[p]):
                R.add(u)
        assert active==R
        pairs=[e for e in O if bit(e[0][0])==bit(e[1][0])]
        left=[e for e in pairs if not R.intersection(e)]
        deletions=P|R|{e[0] for e in left}
        for k in (0,1):
            X={2*x+h for x in A}|{2*x+2*h*(bit(x)^k) for x in A
                                  if (x,bit(x)^k) not in deletions}
            assert all((x+z)%2 or (x+z)//2 not in X for x,z in combinations(X,2))
        return len(R)+len(left),len(R)+len(pairs)
    grid=[[0]+[v+1 for v in A if v%2==p] for p in (0,1)]
    costs=[bill(t) for t in product(*grid)]
    assert sweep(A,O,groups)==min(costs)[0]
    base=min(bill((v,v))[0] for v in [0]+[x+1 for x in A])
    return 1,len(costs),sum(len(v)>1 for v in groups.values()),sum(a<b for a,b in costs),int(min(costs)[0]<base)
tot=[0]*5
for h in [7,9,11]:
    for tail in combinations(range(1,2*h+3),6):
        A=(0,)+tail
        if len({v%h for v in A})<7 or any((x+z)%2==0 and (x+z)//2 in A for x,z in combinations(A,2)):continue
        result=check(A,h)
        if result:tot=[a+b for a,b in zip(tot,result)]
print('sources, threshold pairs, repeated groups, credits, improvements',*tot)
