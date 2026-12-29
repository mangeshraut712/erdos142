from itertools import combinations,product
from math import gcd
from collections import Counter
def aps(A,k):
    for a,b in combinations(sorted(A),2):
        E=tuple(a+j*(b-a) for j in range(k))
        if all(x in A for x in E):yield E
def predicted(A,k,h,u):
    ret=[set() for _ in range(h)]
    for x,y in product(A,repeat=2):
        for d in (y-x,y-x-h):
            for t in range(1,2*h):
                if (t-(u-2)*d)%h or 2*d+t<=0:continue
                for s in range(2*h):
                    W=tuple(x+j*d+h*((s+j*t)//(2*h)) for j in range(k))
                    if W[1]!=y or not set(W)<=set(A):continue
                    c=(s-(u-2)*x)%h
                    E=tuple(2*x+s+j*(2*d+t) for j in range(k))
                    ret[c].add(E)
    return ret
C=Counter()
for k in (3,4,5,6):
    for n in range(k,10):
        for g in range(n,0,-1):
            sets=[S for S in combinations(range(n),g) if not list(aps(S,k))]
            if sets:break
        for A in sets:
            for h in range(1,8,2):
                for u in range(h):
                    if gcd(u,h)!=1:continue
                    for c,P in enumerate(predicted(A,k,h,u)):
                        T={2*x+((u-2)*x+c)%h+i*h:x for x in A for i in (0,1)}
                        E=set(aps(T,k))
                        assert P==E
                        seen=set()
                        for e in E:
                            W=tuple(T[v] for v in e)
                            assert k==3 or W not in seen
                            seen.add(W)
                            gaps=[y-x for x,y in zip(W,W[1:])]
                            assert len(set(gaps))==2 and max(gaps)-min(gaps)==h
                            if any(x==y for x,y in zip(gaps,gaps[1:])):C['zeros']+=1
                        C['tests']+=1;C['lifts']+=len(E)
    print(k,C)
