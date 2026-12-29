"""Exact comparisons for local threshold flips on even components."""
from itertools import combinations,product
from functools import lru_cache
def free(A):
    return not any((u+v)%2==0 and (u+v)//2 in A for u,v in combinations(A,2))
def test(A,h):
    P=set();O=[];H=[]
    for x,z in combinations(A,2):
        for y in A:
            d=x+z-2*y
            i=int(d<0)
            if abs(d)==h:
                P.add((y,1-i));O.append(((x,i),(z,i)))
            if abs(d)==2*h:H.append(((x,i),(y,1-i),(z,i)))
    if not O or not H:return
    O=[e for e in O if not P.intersection(e)]
    H=[e for e in H if not P.intersection(e)]
    parent={x:x for x in A}
    for e in H:
        old={parent[x] for x,i in e}
        parent={x:min(old) if c in old else c for x,c in parent.items()}
    C=sorted(set(parent.values()))
    W={}
    @lru_cache(None)
    def matching(U):
        if not U:return 0
        x,*r=U
        return max([matching(tuple(r))]+[abs(W[x,y])+matching(tuple(z for z in r if z!=y)) for y in r])
    def price(c,t):
        inner=sum(parent[x]==parent[z]==c and x<t<=z for (x,i),(z,j) in O)
        centers=set()
        for (x,i),(y,j),(z,k) in H:
            if parent[y]==c and (x<t)==(z<t)!=(y<t):
                assert (y<t<=y+h) if j==1 else (y-h<t<=y)
                centers.add((y,j))
        return inner-len(centers)
    def evaluate(cuts):
        W.update({p:0 for p in combinations(C,2)})
        for (x,i),(z,j) in O:
            a,b=parent[x],parent[z]
            if a!=b:W[tuple(sorted((a,b)))]+=1 if (x<cuts[a])==(z<cuts[b]) else -1
        matching.cache_clear()
        bound=2*(len(P)+len(O)-sum(price(c,cuts[c]) for c in C))-sum(parent[x]!=parent[z] for (x,i),(z,j) in O)-matching(tuple(C))
        best=10**6
        for signs in product((0,1),repeat=len(C)):
            s={x:(x<cuts[parent[x]])^signs[C.index(parent[x])] for x in A}
            bill=0
            for b in (0,1):
                keep={(x,s[x]^b) for x in A}
                pay=(P&keep)|{e[0] for e in O if keep.issuperset(e)}|{e[1] for e in H if keep.issuperset(e)}
                Y={2*x+h for x in A}|{2*x+2*h*i for x,i in keep-pay}
                assert free(Y)
                bill+=len(pay)
            best=min(best,bill)
        assert 2*best<=bound
        return bound//2
    base=evaluate(dict.fromkeys(C,0))
    cuts={c:max([0]+[x+1 for x in A if parent[x]==c],key=lambda t:price(c,t)) for c in C}
    value=evaluate(cuts)
    return 1,2**len(C),int(value<base),int(value>base)
for h in (5,7,9,11,13):
    total=[0]*4
    for A in combinations(range(2*h+3),5):
        if A[0] or len({x%h for x in A})<5 or not free(set(A)):continue
        row=test(A,h)
        if row:total=[u+v for u,v in zip(total,row)]
    print(h,*total)
