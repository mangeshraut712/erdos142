from itertools import permutations,combinations
from collections import Counter,defaultdict
from random import Random
rng=Random(142)
cases=changes=0
for n in range(6,17):
 for trial in range(30):
    A=sorted(rng.sample(range(n),rng.randrange(5,n+1)))
    lists=defaultdict(list)
    supports=defaultdict(set)
    triples=list(permutations(A,3))
    rng.shuffle(triples)
    for x,y,z in triples:
        h=abs(x+z-2*y)
        if not h:continue
        supports[h].add(tuple(sorted((x,y,z))))
        if all(set(row).isdisjoint((x,y,z)) for row in lists[h]):
            lists[h].append((x,y,z))
    idx=[h for h in lists if len(lists[h])>=min(2,len(A)//3)]
    if not idx:continue
    b=min(len(lists[h]) for h in idx)
    groups=defaultdict(list)
    for h in idx:
        for x,y,z in lists[h][:b]:groups[2*y-z].append((x,h))
    counts={}
    for p in idx:
        pairs={}
        for x,y,z in lists[p][:b]:
            for X,h in groups[2*y-z]:
                assert (X,z) not in pairs
                pairs[X,z]=(y,h)
        counts[p]=pairs
    J=len(idx)
    pairs=max(counts.values(),key=len)
    assert 3*n*len(pairs)>=J*b*b
    out=set()
    for (x,z),(y,h) in pairs.items():
        for u,v in pairs:
            if u+v!=x+z:continue
            assert abs(u+v-2*y)==h
            assert (u,y,v) not in out
            out.add((u,y,v))
            if len({u,y,v})==3: assert tuple(sorted((u,y,v))) in supports[h]
            changes+=int((u,v)!=(x,z))
    assert 2*n*len(out)>=len(pairs)**2
    assert len(out)<=6*sum(len(supports[h]) for h in idx)+6*n*J
    cases+=1
print(cases,'systems;',changes,'nonidentity substitutions')
