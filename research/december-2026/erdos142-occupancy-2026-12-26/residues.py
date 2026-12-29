"""Finite version of (237), with exact clipping. All odd q up to 9."""
from collections import Counter
from functools import lru_cache
from pathlib import Path
def triple(X):
    return any(X&(X>>d)&(X>>(2*d)) for d in range(1,X.bit_length()//2+1))
@lru_cache(None)
def permitted(q,c):
    Ts=[]
    for mask in range(1<<q):
        T=[i for i in range(q) if mask>>i&1]
        if all(i==j or (i+j+2*l-2*c)%q for i in T for j in T for l in T):
            Ts.append(T)
    return Ts
r={}
for line in Path("base3").read_text().splitlines():
    k,n,m,e,X=map(int,line.split())
    if not e:r[n]=m
stats=Counter()
for n in range(2,17):
    for X in range(1,1<<n):
        if triple(X) or 2*X.bit_count()<=r[2*n]:continue
        A=[i for i in range(n) if X>>i&1]
        stats['sets']+=1
        for q in (1,3,5,7,9):
            occ=Counter((x%q,x%2) for x in A)
            parity=[int(occ[i,1]>occ[i,0]) for i in range(q)]
            for c in range(q):
                h=next(j for j in range(-q,q+1,2) if (2*n-2+j-2*c)%q==0)
                for T in permitted(q,c):
                    B=[x for x in A if x%q in T and x%2==parity[x%q]]
                    if h<0:B=[n-1-x for x in B]
                    target=sum((1<<(2*x))+(1<<(2*(n-1-x)+abs(h))) for x in B)
                    assert not triple(target)
                    clip=(target>>(2*n)).bit_count()
                    assert 2*(len(A)-len(B))+clip>=2*len(A)-r[2*n]
                    stats['constraints']+=1
                    stats['tight']+=2*len(B)-clip==r[2*n]
print(dict(stats))
