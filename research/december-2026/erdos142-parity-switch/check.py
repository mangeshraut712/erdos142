from collections import Counter
from itertools import combinations,product
def subsets(A):
    return (set(s) for i in range(len(A)+1) for s in combinations(A,i))
def hit(F):
    return next(len(S) for S in subsets(set().union(*F)) if all(e&S for e in F))
def verify(A,C,B0,B1,r,E,k):
    K=A&C
    X=A-C
    W=C-A
    color=lambda x:x//2%2
    gap=len(A)-len(C)-sum(r-len(C)-len(B) for B in [B0,B1])
    objects=[]
    charges=0
    tagged={}
    for i,B in enumerate((B0,B1)):
        U=C|B|{x for x in X if color(x)==i}
        L=[e for e in E if e<=U]
        assert all(e&X for e in L)
        L0=[e for e in L if not e&W]
        assert all(e&B for e in L0)
        objects+=L0
        tagged[i]=L
        fixed=[e for e in L if all(color(w)==i for w in e&W)]
        for e in fixed:
            if e&B:
                if k==3 and len(e&B)==2:continue
                assert any(color(y)!=i for y in e&K)
            elif not any(color(y)!=i for y in e&K):
                assert all(color(y)==i for y in e)
        charges+=hit(fixed)
    assert charges>=gap
    for e,f in product(tagged[0],tagged[1]):
        if e&f&W:
            if k<=4:assert not(e&B0 and f&B1)
            objects.append(e|f)
    assert 2*hit(objects)>=gap
    # Exhaust all choices of one W site per applicable edge.
    opts=[[(i,w) for w in e&W] for i,L in tagged.items() for e in L if e&W]
    mark_rows=[(i,e) for i in (0,1) for e in tagged[i] if e&W]
    singles=[{(i,x) for x in e} for i in (0,1) for e in tagged[i] if not e&W]
    for proj in product(*opts):
        D=[{w for j,w in proj if j==i} for i in (0,1)]
        a=sum(hit([e for e in tagged[i] if not e&W]) for i in (0,1))
        assert gap+len(W-D[0]-D[1])<=a+len(D[0]&D[1])
        pairs=[{(i,x) for x in e}|{(j,x) for x in f}
               for ((i,e),(_,w)),((j,f),(_,v)) in combinations(zip(mark_rows,proj),2)
               if i!=j and w==v]
        if gap+len(W-D[0]-D[1])>0:
            assert hit(singles+pairs)>=gap+len(W-D[0]-D[1])
            c['positive tagged checks']+=1
        c['projections']+=1
    c['tests']+=1
    if gap>0:
        c['positive']+=1
        if W:c['positive with W']+=1
    if any(e&f&W for e,f in product(tagged[0],tagged[1])):c['pairs']+=1
# Independent direct three-state optimization versus projected graphs.
def cycles(A,C,B,r,E):
    V=A^C
    K=A&C
    X=A-C
    W=C-A
    F=[e for e in E if e<=A|C|B]
    opts=[]
    for e in F:
        T=e&V
        if len(T)==1:opts.append([T])
        elif e&B:opts.append([set(t) for t in combinations(T,2)])
        else:opts.append([{x,w} for x in e&X for w in e&W])
    if len(V)>6 or len(F)>6:return
    def cost(edges):
        return min(len(V-S) for S in subsets(V) if any(
            all(not e<=K|B|T and not e<=K|B|(S-T) for e in edges) for T in subsets(S)))
    target=cost(F)
    assert target>=len(A)+len(C)+2*len(B)-2*r
    def bip(edges):
        P=set().union(*(e for e in edges if len(e)==1))
        for D in subsets(V-P):
            colors={}
            G={x:set() for x in V-P-D}
            for e in edges:
                if e<=G.keys():
                    x,y=e
                    G[x].add(y); G[y].add(x)
            for v in G:
                if v in colors:continue
                colors[v]=0; todo=[v]
                while todo:
                    x=todo.pop()
                    for y in G[x]:
                        if y not in colors:
                            colors[y]=1-colors[x]; todo.append(y)
            if all(colors[x]!=colors[y] for x in G for y in G[x]):
                return len(P)+len(D)
    costs=[]
    for proj in product(*opts):
        costs.append(bip(proj))
        if k<=4:
            for e,t in zip(F,proj):
                if e&B and len(t)==2:assert len({x//2%2 for x in t})==2
    assert min(costs)==target
    c['cycle instances']+=1
    c['cycle projections']+=len(costs)
    if target>len(set().union(*(e&V for e in F if len(e&V)==1))):c['cycles necessary']+=1

c=Counter()
for k in (3,4,5):
    for n in range(k,8):
        E=[{x+j*d for j in range(k)} for d in range(1,2*n) for x in range(2*n-(k-1)*d)]
        free=lambda S:all(not e<=S for e in E)
        r=max(len(S) for S in subsets(range(2*n)) if free(S))
        rows=[A for A in subsets(range(0,2*n,2)) if free(A)]
        g=max(map(len,rows))
        for C in rows:
            if not g-2<=len(C)<g:continue
            choices=[{x+1 for x in T} for T in rows if len(T)>=g-1 and free(C|{x+1 for x in T})]
            for A in rows:
                if len(A)!=g:continue
                for B0,B1 in product(choices,repeat=2):
                    if len(A-C)>4 or len(choices)>12:continue
                    if B0==B1:cycles(A,C,B0,r,E)
                    verify(A,C,B0,B1,r,E,k)
    print(k,c)
