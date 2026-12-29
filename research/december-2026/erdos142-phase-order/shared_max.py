"""Independent finite checks of DM via physical triples and exact set cover."""
from itertools import combinations as choose
from math import comb
from functools import lru_cache

H = (1, 3, 5, 7)

def maxima(n):
    triples = [{x, x+d, x+2*d} for d in range(1,n) for x in range(n-2*d)]
    for size in range(n,0,-1):
        good = [A for A in choose(range(n),size) if not any(r.issubset(A) for r in triples)]
        if good:
            return good

def check(A,n):
    rows = set()
    for h in H:
        source = {2*x+i:x for x in A for i in (0,h) if 2*x+i < 2*n}
        for x,y in choose(sorted(source),2):
            z = 2*y-x
            if (y-x)%2 and z in source:
                rows.add((h,frozenset(source[u] for u in (x,y,z))))
    masks, degrees = {}, {}
    for i,(h,r) in enumerate(sorted(rows,key=lambda w:(w[0],sorted(w[1])))):
        for x in r:
            key = ('local',h,x)
            masks[key] = masks.get(key,0) | (1<<i)
        for p in choose(sorted(r),2):
            degrees.setdefault(p,set()).add(h)
            masks[p] = masks.get(p,0) | (1<<i)
    D = max([1]+[len(v) for v in degrees.values()])
    @lru_cache(None)
    def cost(mask):
        if not mask:
            return 0
        bit = mask & -mask
        return 1+min(cost(mask & ~v) for v in masks.values() if v & bit)
    B = cost((1<<len(rows))-1)
    cost.cache_clear()
    c = [len(A)]*5
    for b in range(len(A)+1):
        for X in choose(A,b):
            cleared = 4-len({h for h,r in rows if r.isdisjoint(X)})
            for t in range(cleared+1):
                c[t] = min(c[t],b)
    for t in range(1,5):
        assert c[t]*comb(4,t) <= B*(comb(4,t)-comb(4-D,t))
    return D,B,c

print('n rank maxima strict_integer_improvements_over_union_bound')
for n in range(6,17):
    opt = maxima(n)
    count = 0
    for A in opt:
        D,B,c = check(A,n)
        for t in range(1,5):
            count += B*(comb(4,t)-comb(4-D,t))//comb(4,t) < min(B,B*D*t//4)
    print(n,len(opt[0]),len(opt),count)
