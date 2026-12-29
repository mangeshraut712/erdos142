from itertools import product, permutations
from collections import Counter
from random import Random
rng=Random(142)
tests=outputs=0
for n in (20,32,44):
    for trial in range(12):
        q=5
        rows={1:[],3:[]}
        triples=list(permutations(range(n),3))
        rng.shuffle(triples)
        for x,y,z in triples:
            h=x+z-2*y
            if h%q or abs(h)//q not in rows:continue
            group=rows[abs(h)//q]
            if any(set(row[:3])&{x,y,z} for row in group):continue
            group.append((x,y,z,1 if h>0 else -1))
        for l in rows:
            group=rows[l]
            rows[l]=max(([r for r in group if r[-1]==s] for s in (-1,1)),key=len)
        b=min(map(len,rows.values()))
        for l in rows:rows[l]=rows[l][:b]
        for shifts in ([0,1,2],[0,2,5,7]):
            X=[{s*x for x,y,z,s in group} for group in rows.values()]
            # signed first coordinates convert both orientations to a positive increment
            box=list(product(*X))
            counts=Counter((a+2*u,c+6*u) for a,c in box for u in shifts)
            lhs=sum(v*v for v in counts.values())
            rhs=0
            for u,v in product(shifts,repeat=2):
                mult=1
                for l,group,S in zip(rows,rows.values(),X):
                    out=[]
                    for x,y,z,s in group:
                        a=s*x+2*l*(u-v)
                        if a not in S:continue
                        out.append((abs(a),y,z))
                    assert len(set(sum((list(t) for t in out),[])))==3*len(out)
                    assert all(abs(a+z-2*y)==l*abs(q+2*(u-v)) for a,y,z in out)
                    outputs+=len(out)
                    mult*=len(out)
                rhs+=mult
            assert lhs==rhs
            tests+=1
print(tests,"energy identities and",outputs,"transferred triples")
