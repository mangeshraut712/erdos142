from itertools import combinations,product
from collections import defaultdict
tests=rows=0
for n in range(3,11):
 for mask in range(1,1<<n):
    A={x for x in range(n) if mask>>x&1}
    if any(2*y-x in A for x,y in combinations(sorted(A),2)): continue
    W=n//2
    hits=defaultdict(set)
    for x,y,z in product(A,repeat=3):
        if x%2 or not z%2:continue
        h=abs(x+z-2*y)
        if h>=2*W: continue
        for i,(label,site) in enumerate(((x+z,y),(2*y-z,x),(2*y-x,z))):
            hits[i,label].add((h,site))
        rows+=1
    for (i,a),visits in hits.items():
        sites={v for h,v in visits}
        assert len(visits)==len(sites)
        pool=range((a-2*W+1)//2,(a+2*W+1)//2) if i==0 else range(a-2*W+1,a+2*W,2)
        assert sites<=set(pool) and len(pool)==2*W
    tests+=1
print(tests,'free sources;',rows,'odd defect rows')
