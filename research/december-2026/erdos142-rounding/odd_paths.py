"""FW. Exhaustive adjacent payment checks on filtered maximum sources."""
from itertools import combinations
from functools import lru_cache
from collections import Counter
from math import gcd, factorial

def maxima(n,k):
    aps=[set(range(x,x+k*d,d)) for d in range(1,n)
         for x in range(n-(k-1)*d)]
    for size in range(n,0,-1):
        sol=[a for a in combinations(range(n),size) if not any(p.issubset(a) for p in aps)]
        if sol:return sol

def pair(x,y):return tuple(sorted((x,y)))

@lru_cache(None)
def cover(rows):
    if not rows:return 0
    return 1+min(cover(frozenset(r for r in rows if p not in r)) for p in min(rows,key=len))

def check(B,q,k,n,c,heights=None):
    rows=[]
    runs=[]
    graph={}
    for h in (range(q,2*n,2*q) if heights is None else heights):
        T={2*x+i*h:x for x in B for i in [0,1] if 2*x+i*h<2*n}
        for x,y in combinations(sorted(T),2):
            d=y-x
            if d%2==0 or x-d in T:continue
            w=[]
            while x in T:
                w.append(T[x])
                x+=d
            if len(w)<k:continue
            assert len(w)<=2*k-2
            edges=[pair(a,b) for a,b in zip(w,w[1:])]
            runs.append(edges)
            for j in range(len(w)-k+1):
                word=w[j:j+k]
                assert len(set(word))==k
                rows.append(frozenset(edges[j:j+k-1]))
                for stride in range(1,k,2):
                    for r in range(stride):
                        v=word[r::stride]
                        path=[pair(a,b) for a,b in zip(v,v[1:])]
                        for p in path:graph.setdefault(p,set())
                        for a,b in zip(path,path[1:]):
                            graph[a].add(b)
                            graph[b].add(a)
    if not rows:return
    c['instances']+=1
    pos={}
    for p in graph:
        assert len(graph[p])<=2
        if p in pos or len(graph[p])==2:continue
        while True:
            pos[p]=len(pos)
            nxt=graph[p]-pos.keys()
            if not nxt:break
            p,=nxt
    assert len(pos)==len(graph)
    intervals=sorted((max(map(pos.__getitem__,r)),min(map(pos.__getitem__,r))) for r in rows)
    end=-1
    greedy=0
    for hi,lo in intervals:
        assert hi-lo==k-2
        if lo>end:
            greedy+=1
            end=hi
    assert greedy==cover(frozenset(rows))
    spans=sorted((min(map(pos.__getitem__,r)),max(map(pos.__getitem__,r))) for r in runs)
    last=-1
    pending=saving=0
    for lo,hi in spans:
        assert lo>=last
        if lo!=last or hi-lo>k-1:pending=0
        if hi-lo==k-2:
            saving+=pending
            pending=1-pending
        last=hi
    assert greedy==len(runs)-saving
    c['runs']+=len(runs)
    c['saved']+=saving
    c['words']+=len(rows)
    cover.cache_clear()

if __name__=='__main__':
    for k in range(3,7):
        c=Counter()
        for n in range(k,16):
            for A in maxima(n,k):
                c['maxima']+=1
                for q in range(3,n+1,2):
                    if gcd(q,factorial(k-1))!=1:continue
                    for order in [A,A[::-1]]:
                        B=set({x%q:x for x in order}.values())
                        check(B,q,k,n,c)
        print(k,dict(c),flush=True)

    for k in range(3,31):
        q=127
        A=20*k*q+1
        B=[0]
        for j in range(2*k-3):
            gap=A if (j-k)%2==0 else A+(q if j<k-2 else 3*q)
            B.append(B[-1]+gap)
        assert len(set(x%q for x in B))==len(B)
        for a,b in combinations(B,2):
            assert not all(a+i*(b-a) in B for i in range(k))
        c=Counter()
        check(B,q,k,B[-1]+2*q,c,(q,3*q))
        assert c['words']==c['runs']==2 and c['saved']==1
    print('Two-run examples passed for k=3,...,30')
