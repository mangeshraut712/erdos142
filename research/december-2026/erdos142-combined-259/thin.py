from verify import *
from math import gcd,factorial
from itertools import combinations
def examine(A,n,k,q):
    assert gcd(q,factorial(k-1))==1
    T=tuple(range(1,n//q+1,2))
    occupied=Counter(x%q for x in A)
    Y=[x for x in A if occupied[x%q]==1]
    assert len(set(x%q for x in Y))==len(Y)
    data=defaultdict(set)
    roles=defaultdict(set)
    counts=Counter()
    for t in T:
        ws=words(Y,2*n,k,q*t)
        for w in ws:
            assert len(set(x%q for x in w))==k
            assert all(abs(w[i]-2*w[i+1]+w[i+2])==q*t for i in range(k-2))
            counts[t]+=1
            stats['words']+=1
            for i,j in combinations(range(k),2):
                a,b=sorted((w[i],w[j]))
                data[a,b].add(t)
                roles[a,b,j-i].add(t)
    assert all(len(v)<=(2 if d==1 else 1) for (a,b,d),v in roles.items())
    assert all(len(v)<=k for v in data.values())
    stats['pairs']+=len(data)
    stats['projections']+=1
    maxd=max(map(len,data.values()),default=0)
    if maxd>record[k]:
        record[k]=maxd
        print('max',k,maxd,'n',n,'q',q,'set',Y,'pair',next((a,b,v) for (a,b),v in data.items() if len(v)==maxd))
record=Counter()
for p in ['triple.log','four.log']:
    cases,bounds=completed('sample/'+p)
    for k,n,_,mask,*_ in cases:
        A=[x for x in range(n) if mask>>x&1]
        for q in range(3,n,2):
            if gcd(q,factorial(k-1))==1:examine(A,n,k,q)
for k in [3,4,5,6]:
    q=7
    for which in product(range(4),repeat=q):
        A=sorted(i+q*x for i,x in enumerate(which))
        if any(all(x+j*(y-x) in A for j in range(2,k)) for x,y in combinations(A,2)):continue
        examine(A,q*4,k,q)
print(stats,record)
