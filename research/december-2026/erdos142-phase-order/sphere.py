from itertools import product
from collections import defaultdict
from math import factorial
for k in range(3,8):
    groups=defaultdict(list)
    for v in product(range(4),repeat=4):
        groups[sum(x*x for x in v)].append(v)
    V=max(groups.values(),key=len)
    B=16*k
    D=B**4
    q=1+100*k*factorial(k)*D
    arms=[]
    R={}
    for i,v in enumerate(V):
        b=D+sum(x*B**j for j,x in enumerate(v))
        h=q*(1+2*(i%3))
        w=tuple(j*b+j//2*h for j in range(k))
        arms.append(w)
        for x in w:assert R.setdefault(x%q,x)==x
    found=set()
    for x in R:
        for y in R:
            if x==y:continue
            t=[(x+j*(y-x))%q for j in range(k)]
            if all(z in R for z in t):
                w=tuple(R[z] for z in t)
                found.add(min(w,w[::-1]))
    assert found==set(arms)
    print(k,len(R),len(found))
