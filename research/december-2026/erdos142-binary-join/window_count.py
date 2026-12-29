from collections import defaultdict,Counter
from itertools import product
from random import Random
rng=Random(142)
tests=words=0
for w in range(1,46,4):
 for _ in range(5):
    n=900
    h=rng.randrange(1,100,2)
    sites=set(range(n))
    rows=[]
    for _ in range(1200):
        x,y=rng.sample(range(n),2)
        z=h+2*y-x
        if len({x,y,z})==3 and {x,y,z}<=sites:
            rows.append((x,y,z))
            sites.difference_update((x,y,z))
    d=max(1,len(rows)*w//n)
    groups=defaultdict(list)
    for r in rows:
        for i,a in enumerate(r):groups[i,a//(2*w),a%2].append(a)
    loads=Counter()
    mult=Counter()
    for r in rows:
        choices=[]
        for i,a in enumerate(r):
            g=groups[i,a//(2*w),a%2]
            start=g.index(a)//d*d
            choices.append(g[start:start+d])
        if min(map(len,choices))<d:continue
        for x,y,z in product(*choices):
            t=abs(x+z-2*y)
            assert t%2 and abs(t-h)<=8*(w-1)
            mult[x,y,z]+=1
            for a in (x,y,z):loads[t,a]+=1
            words+=1
    assert max(mult.values(),default=0)<=d
    assert max(loads.values(),default=0)<=2*d*d
    tests+=1
print(tests,'systems,',words,'ordered outputs with multiplicity')
