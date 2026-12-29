"""Integer distance checks of the weighted separation in FL."""
from itertools import combinations
from random import Random
from collections import Counter
rng=Random(142)
c=Counter()
def components(V,G):
    live=set(V)
    while live:
        q=[live.pop()]
        for v in q:
            new=live&G[v]
            live-=new
            q.extend(new)
        yield set(q)
for _ in range(6000):
    V=set(range(10))
    T=set(rng.sample(sorted(V),rng.randrange(2,9)))
    G={v:set() for v in V}
    for v,w in combinations(V,2):
        if rng.randrange(6)==0:
            G[v].add(w);G[w].add(v)
    wt={v:rng.randrange(7) for v in V}
    def cheap(P,s):
        v=P[-1]
        if len(P)>=3 and v in T and (v-P[0])%2:return True
        return any(cheap(P+[w],s+wt[w]) for w in G[v] if w not in P and s+wt[w]<16)
    if any(cheap([v],wt[v]) for v in T):continue
    c["graphs"]+=1
    W={v for v in V if wt[v]<4}
    H={v:{w for w in G[v]&W if not(v in T and w in T and (v-w)%2)} for v in W}
    d={v:wt[v] if v in T else 100 for v in W}
    for _ in W:
        for v in W:d[v]=min([d[v]]+[d[w]+wt[v] for w in H[v]])
    total=0
    for r in range(4):
        live={v for v in W if not d[v]-wt[v]<=r<d[v]}
        total+=len(V-live)
        for C in components(live,G):
            a,b=({v for v in C&T if v%2==p} for p in (0,1))
            if not a or not b:continue
            assert min(len(a),len(b))==1 and all(w in G[v] for v in a for w in b)
            c["stars"]+=1
        c["layers"]+=1
    assert total<=sum(wt.values())
print(dict(c))
