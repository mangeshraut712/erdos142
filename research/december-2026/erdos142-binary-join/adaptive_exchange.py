from itertools import permutations
from collections import defaultdict
from random import Random
rng=Random(259)
tests=pruned=blocked=0
for n in range(8,21):
 for _ in range(25):
    lists=defaultdict(list)
    masks={h:set(rng.sample(range(n),rng.randrange(1,n//3+1))) for h in range(1,2*n)}
    supports=defaultdict(set)
    entries=list(permutations(range(n),3))
    rng.shuffle(entries)
    for x,y,z in entries:
        h=abs(x+z-2*y)
        if not h or masks[h].intersection((x,y,z)):continue
        supports[h].add(tuple(sorted((x,y,z))))
        if all(set(row).isdisjoint((x,y,z)) for row in lists[h]):
            lists[h].append((x,y,z))
    groups=defaultdict(list)
    for h,rows in lists.items():
        for x,y,z in rows:groups[2*y-z].append((x,h))
    for p,rows in lists.items():
        lost=defaultdict(int)
        pairs={}
        for x,y,z in rows:
            for X,h in groups[2*y-z]:
                if y in masks[h] or X in masks[p]:
                    lost[h]+=1
                    continue
                assert (X,z) not in pairs
                pairs[X,z]=(y,h)
        for h,v in lost.items():
            assert v<=2*len(masks[h]-masks[p])+2*len(masks[p]-masks[h])
            pruned+=v
        out=set()
        for (x,z),(y,h) in pairs.items():
            bad=0
            for u,v in pairs:
                if u+v!=x+z:continue
                if {u,v}&masks[h]:
                    bad+=1
                    continue
                assert (u,y,v) not in out
                out.add((u,y,v))
                assert abs(u+v-2*y)==h
                if len({u,y,v})==3:assert tuple(sorted((u,y,v))) in supports[h]
            assert bad<=2*len(masks[h]-masks[p])
            blocked+=bad
        tests+=1
print(tests,'references,',pruned,'first-stage exclusions,',blocked,'second-stage exclusions')
