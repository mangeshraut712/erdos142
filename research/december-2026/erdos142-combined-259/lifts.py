"""Direct enumeration of two finite lifts using the maximum triple-free seed {0,1,3,4}."""
from itertools import product, combinations
from math import prod
from collections import Counter
from verify import words
seed=(0,1,3,4)
W=6
def instance(B,m,q,tau):
    D=prod(2*b for b in B)
    assert q>18*W*D and q%2==1
    X={}
    for a,f,u in product(range(3),seed,product(*(range(b) for b in B))):
        v=sum(x*prod(2*b for b in B[:j]) for j,x in enumerate(u))
        height=sum((1<<j)*x*x for j,x in enumerate(u))
        X[a,f,u]=(4*a*W+f)*D+v+q*(height+tau*(a==2))
    return X
def free(A):
    S=set(A)
    return not any((x+z)%2==0 and (x+z)//2 in S for x,z in combinations(A,2))
for B in [(8,),(7,5),(6,5,4)]:
    m=2**len(B)
    D=prod(2*b for b in B)
    q=32*W*D+1
    plus=instance(B,m,q,1);zero=instance(B,m,q,2*m+1)
    n=max(zero.values())+q*m+1
    assert all(plus[x]%(2*q)==zero[x]%(2*q) for x in plus)
    assert len({x%q for x in plus.values()})==len(plus)
    assert free(plus.values()) and free(zero.values())
    seen=set()
    for t in range(m):
        h=q*(1+2*t)
        assert not words(zero.values(),2*n,3,h)
        mixed=words(plus.values(),2*n,3,h)
        delta=[t>>j&1 for j in range(len(B))]
        used=set()
        for f,u in product(seed,product(*(range(r,b-r) for b,r in zip(B,delta)))):
            x=plus[0,f,tuple(i-r for i,r in zip(u,delta))]
            y=plus[1,f,u]
            z=plus[2,f,tuple(i+r for i,r in zip(u,delta))]
            assert (x,y,z) in mixed or (z,y,x) in mixed
            assert used.isdisjoint([x,y,z])
            used.update([x,y,z])
        assert len(used)==3*len(seed)*prod(b-2*r for b,r in zip(B,delta))
        for w in mixed:
            for p in combinations(sorted(w),2):
                assert p not in seen
                seen.add(p)
        print(B,len(plus),t,len(mixed),len(used)//3,flush=True)
