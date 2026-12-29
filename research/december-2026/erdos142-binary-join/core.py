import random
rng=random.Random(142)
from collections import defaultdict
cases=shared=bad=0
for k in (9,10):
 for n in range(27,160):
    Z={i for i in range(n) if rng.random()<0.88}
    runs=[]
    for d in range(1,n//(k-1)+1,2):
        for x in Z:
            if x-d in Z:continue
            r=1
            while x+r*d in Z:r+=1
            if k<=r<=2*k-2:runs.append((x,d,r))
    T=defaultdict(list)
    for x,d,r in runs:
        for a in (1,3):
            for i in range(r-2*a):
                T[x+i*d,a*d].append((x,d,r))
    assert all(len(v)<=2 for v in T.values())
    G=defaultdict(set)
    for (x,d),v in T.items():
        if len(v)<2:continue
        shared+=1
        if all(y+(r-k)*e<=x+d<=y+(k-1)*e for y,e,r in v):
            u,w=v
            def parity(r):
                t=r[1]; b=0
                while t%3==0:t//=3;b^=1
                return b
            assert parity(u)!=parity(w)
            if parity(u):u,w=w,u
            G[u].add(w)
        else:bad+=1
    mate={}
    def add(u,seen):
        for w in G[u]-seen:
            if w in seen:continue
            seen.add(w)
            if w not in mate or add(mate[w],seen):
                mate[w]=u
                return True
        return False
    for u in G:add(u,set())
    S=2*k-8
    assert S*(len(runs)-len(mate))<=len(T)+sum(max(0,2*(r-k-4)) for x,d,r in runs)
    cases+=1
print(cases,shared,bad)
