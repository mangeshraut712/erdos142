from itertools import product
from math import prod
for B in [(5,4),(6,5,4)]:
 q=1001*prod(2*b for b in B)
 def site(i,x):
    r=i
    for b,t in zip(B,x):r=r*2*b+t
    return r+q*(sum(2**j*t*t for j,t in enumerate(x))+(i==2))
 A={site(i,x) for i in range(3) for x in product(*map(range,B))}
 assert len(A)==3*prod(B)==len({x%q for x in A})
 assert all(x==y or 2*y-x not in A for x in A for y in A)
 pairs=set()
 for t in range(2**len(B)):
    h=q*(2*t+1)
    used=set()
    for x in product(*(range(1,b-1) for b in B)):
        a,b,c=[site(i,[v+(i-1)*((t>>j)&1) for j,v in enumerate(x)]) for i in range(3)]
        assert 2*a+2*c==2*(2*b+h) and a!=c
        assert not used.intersection([a,b,c])
        used.update([a,b,c])
        for p in [(a,b),(b,c),(a,c)]:
            assert p not in pairs
            pairs.add(p)
 print(B,len(A),len(pairs),len(used)//3)
