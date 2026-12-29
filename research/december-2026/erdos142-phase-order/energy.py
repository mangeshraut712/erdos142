"""Check the fixed-coordinate energy bounds and losses under full deletion."""
from itertools import product
from collections import Counter
from random import Random
rng=Random(142)
Q=600
for t in (1,3,5,7):
    tests=lost=total=0
    for _ in range(25):
        cells=[rng.sample(range(t*x,t*(x+48),6*t),6) for x in (100,1100,3001)]
        A=set().union(*cells)
        A.update(x+901 for x in cells[0])
        E=sum(v*v for v in Counter(x-y for x,y in product(A,repeat=2)).values())
        def conflict(x,q):
            return any(y!=x and any(b*(x-y)%q==0 for b in (1,2,3)) for y in A)
        rows=[]
        for x,y,z in product(*cells):
            q,r=divmod(x+z-2*y,t)
            assert not r and Q<=q<2*Q and q%6==1
            rows.append(((x,y,z),q))
            total+=1
            lost+=any(conflict(u,q) for u in (x,y,z))
        for i,cell in enumerate(cells):
            for u in cell:
                counts=Counter(q for row,q in rows if row[i]==u)
                bad=[q for q in counts if conflict(u,q)]
                assert sum(c*c for c in counts.values())<=E
                assert sum(counts[q] for q in bad)**2<=len(bad)*E
                tests+=1
    print(t,tests,total,lost)
