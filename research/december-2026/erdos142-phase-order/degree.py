"""Check signed endpoint exchange and bounded-degree selection."""
from collections import Counter,defaultdict
from itertools import combinations
from random import Random
rng=Random(142)
for t in (1,3,5):
    A=list(range(600))
    masks={}
    lists={}
    for q in range(17,60,2):
        masks[q]=set(rng.sample(A,10))
        used=masks[q].copy()
        rows=[]
        order=rng.sample(A,len(A))
        for y in order:
            if y in used:continue
            sign=1 if len(rows)%2 else -1
            for x in order:
                z=sign*t*q+2*y-x
                if 0<=z<len(A) and len({x,y,z})==3 and not used.intersection((x,y,z)):
                    rows.append((x,y,z))
                    used.update((x,y,z))
                    break
            if len(rows)==90:break
        assert len(rows)==90
        lists[q]=rows
    blocks=defaultdict(list)
    for p,rows in lists.items():
        for x,y,z in rows:blocks[2*y-z].append((p,x,y,z))
    paid=Counter()
    outputs=defaultdict(set)
    for block in blocks.values():
        for p,x,y,z in block:
            for q,v,_,_ in block:
                assert abs(v+z-2*y)==t*q
                if {y,z}&masks[q]:paid[p,q]+=1
                elif len({v%q,y%q,z%q})==3:outputs[q].add(tuple(sorted((v,y,z))))
    assert all(c<=2*len(masks[q]-masks[p]) for (p,q),c in paid.items())
    tests=0
    for family in outputs.values():
        for cap in (1,2,3,5):
            deg=Counter()
            chosen=set()
            for row in sorted(family):
                if all(deg[u]<cap for u in row):
                    chosen.add(row)
                    deg.update(row)
            full={u for u in deg if deg[u]==cap}
            assert cap*len(full)<=3*len(chosen)
            assert all(full.intersection(row) for row in family-chosen)
            for row in sorted(chosen):
                assert sum(bool(set(row).intersection(other)) for other in chosen)<=3*cap
            tests+=1
    print(t,len(lists),sum(paid.values()),sum(map(len,outputs.values())),tests)
