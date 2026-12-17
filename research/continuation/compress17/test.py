from itertools import combinations,product
from collections import Counter
from math import lcm
stats=Counter()
assert __debug__ and 3*113**9<128**9
def images(x,d,a,b,r):
    z=(b*x-a*x-r)//(a*d)
    return [x+j*d for j in (z,z+1)]
def search(n):
    edges=[(x,d,sum(1<<(x+i*d) for i in (-1,0,1))) for d in range(1,(n+1)//2) for x in range(d,n-d)]
    def dfs(index,B,labels):
        if labels:
            xs,steps=zip(*labels)
            a,b=(5,4) if len(set(steps))==1 else (8,7)
            period=a*lcm(*steps)
            stats['families']+=1
            stats['both steps']+=a==8
            # r=b*sigma. Changes only at integral r; use endpoints and right limits.
            for r in range(period):
                y=[]
                for x,d in labels:
                    yy=images(x,d,a,b,r)
                    assert all(-a*d<=b*x-a*v-r<a*d and (v-x)%d==0 for v in yy)
                    y+=yy
                assert len(y)==len(set(y))
                assert not any(x+z==2*v for x,v,z in combinations(sorted(y),3))
                assert a*(max(y)-min(y))<=b*(n-1)+2*(a-b)*max(steps)
                stats['shift cells']+=1
        for j in range(index,len(edges)):
            x,d,f=edges[j]
            if B&f or any(max(d,t) not in (min(d,t),2*min(d,t)) for _,t in labels):continue
            if any(g&(B|f)==g and g&f and f!=g for _,_,g in edges):continue
            dfs(j+1,B|f,labels+[(x,d)])
    dfs(0,0,[])
search(24)
print(stats)
# Explicit two-step counterexample. In each translated copy the two sets of images
# have a common element for some shifts. Check all possible global shift cells.
for a,b in ((8,7),(5,4)):
    motif=[0,9,12,13,14,18]
    assert [(x,y,z) for x,y,z in combinations(motif,3) if x+z==2*y]==[(0,9,18),(12,13,14)]
    P=a*9
    ts=[100*P*3**j+j for j in range(P)]
    U=sorted(x+t for x in motif for t in ts)
    V=set(U)
    assert sum(2*y-x in V for x,y in combinations(U,2))==2*P
    for r in range(P):
        assert any(set(images(t+13,1,a,b,r))&set(images(t+9,9,a,b,r)) for t in ts)
    print('all-shift collision',a,b,P,'cells')
