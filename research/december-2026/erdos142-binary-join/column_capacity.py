"""Exhaust occupied subsets, compare direct lifted runs to source capacities."""
from collections import Counter

def runs(S,d,k):
    for x in S:
        if x-d in S:
            continue
        r=1
        while x+r*d in S:
            r+=1
        if r>=k:
            yield x,r

# One representative per residue, staggered by multiples of 11.
cases=hits=double=0
for shifts in [(0,)*11, tuple(i%2 for i in range(11)),(0,1,2,0,1,2,0,1,2,0,1)]:
    U=[i+11*s for i,s in enumerate(shifts)]
    for mask in range(1<<11):
        Y={x for i,x in enumerate(U) if mask>>i&1}
        for k in range(4,10):
            if any(list(runs(Y,d,k)) for d in range(1,17)):
                continue
            cases+=1
            l=k//2
            for d in range(1,33,2):
                source=list(runs(Y,d,l))
                if not source:
                    continue
                used=Counter()
                pairs=set()
                count=0
                for h in (11,33,55):
                    Z={2*x+a for x in Y for a in (0,h)}
                    for z,r in runs(Z,d,k):
                        count+=1
                        hits+=1
                        for j in (0,1):
                            x=(z+j*d-h*((z+j*d)%2))//2
                            a=x
                            while a-d in Y:
                                a-=d
                            used[a]+=1
                            for i in range((r+1-j)//2-1):
                                assert x+i*d not in pairs
                                pairs.add(x+i*d)
                for a,r in source:
                    assert used[a]<=(r-1)//(l-1)
                    assert used[a]<=1+(r==k-1 and k%2==0)
                    double+=used[a]==2
                assert 2*count<=sum((r-1)//(l-1) for a,r in source)
                if k%2:
                    assert k*count<=len(Y)
                    assert 2*count<=len(source)
                    assert count<=sum(r>l and used[a]==1 for a,r in source)
print('free cases',cases,'lifted runs',hits,'double uses',double)
