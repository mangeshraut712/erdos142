from itertools import combinations
from functools import lru_cache
from collections import Counter
from random import Random
rng=Random(142)
c=Counter()
def check(A,p,H):
    rows=[]
    for x,z in combinations(sorted(A),2):
        if (z-x)%2==0:continue
        for y in A:
            h=abs(x+z-2*y)
            if h in H:rows.append((h,frozenset((x,y,z))))
    rows=list(dict.fromkeys(rows))
    n=len(rows)
    if not 1<=n<=23:return
    masks={}
    for i,(h,W) in enumerate(rows):
        assert len(W)==3
        for pair in combinations(sorted(W),2):
            masks[pair]=masks.get(pair,0)|(1<<i)
    assert max(b.bit_count() for b in masks.values())<=3
    T=[b for b in masks.values() if b.bit_count()==3]
    assert all((x-y)%2 for (x,y),b in masks.items() if b.bit_count()==3)
    @lru_cache(None)
    def exact(S):
        if not S:return 0
        return 1+min(exact(S&~b) for b in masks.values() if b&S&-S)
    @lru_cache(None)
    def matching(S):
        if not S:return 0
        i=S&-S
        return max([matching(S^i)]+[1+matching(S^i^(1<<j)) for b in masks.values() if b&i for j in range(n) if (S^i)&b&(1<<j)])
    out=[]
    def select(i,S,t):
        if i==len(T):
            out.append((t,t+S.bit_count()-matching(S)))
            return
        select(i+1,S,t)
        if S&T[i]==T[i]:select(i+1,S^T[i],t+1)
    full=(1<<n)-1
    select(0,full,0)
    best=exact(full)
    assert min(v for t,v in out)==best
    a=max(t for t,v in out)
    greedy=min(v for t,v in out if t==a)
    t0=min(t for t,v in out if v==best)
    saving=n-matching(full)-best
    assert t0<=2*saving<=2*t0
    if t0==2*saving and t0:
        if not c['tight']:print('tight',p,sorted(A),sorted(H),n,t0,saving,sorted(set(out)))
        c['tight']+=1
    c['instances']+=1
    c['with_three']+=bool(a)
    c['improved']+=best<n-matching(full)
    if greedy>best:
        if not c['miss']:print('example',p,sorted(A),sorted(H),n,a,best,greedy,sorted(set(out)))
        c['miss']+=1
for p in [7,11,13,17]:
    for _ in range(2200):
        A={i+p*rng.randrange(8) for i in range(p) if rng.random()<0.92}
        if any((x+z)%2==0 and (x+z)//2 in A for x,z in combinations(A,2)):continue
        H={p*i for i in range(1,17,2) if rng.random()<0.8}
        check(A,p,H)
print(c)
