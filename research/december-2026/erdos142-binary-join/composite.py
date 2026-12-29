from collections import defaultdict
from math import gcd
for P in [6,10,15,30,105]:
    B=4*P**4
    b=[i+3*P*sum(i**r*B**(r-1) for r in range(1,5)) for i in range(P)]
    labels=defaultdict(set)
    for x in range(P):
        for d in range(1,P):
            y,z=(x+d)%P,(x+2*d)%P
            l,r=divmod(b[x]-2*b[y]+b[z],P)
            assert not r and 0<abs(l)<P**20
            labels[l].add((y,min(x,z),max(x,z)))
            assert sum(d%(P//p)==0 for p in [2,3,5,7] if P%p==0)<=1
    assert max(map(len,labels.values()))==1
    print(P,len(labels))
