from itertools import product
from collections import Counter
M=5
B=4*M
F=20*M*M
A={(s,x):F*((s+1)*B**2+x[0]+B*x[1])+sum(i*i for i in x)-(5 if s==1 else 0)
   for s in (-1,0,1) for x in product(range(M),repeat=2)}
S=set(A.values())
assert len(S)==len(A) and all(2*b-a not in S for a in S for b in S if a!=b)
counts=Counter()
for x in product(range(M),repeat=2):
    for z in product(range(-2,3),repeat=2):
        u=sum(i*i for i in z)
        a=(-1,tuple(i-j for i,j in zip(x,z)))
        c=(1,tuple(i+j for i,j in zip(x,z)))
        if a in A and c in A:
            t=A[a]+A[c]-2*A[0,x]
            assert t==2*u-5
            counts[t]+=1
assert all(counts[t] for t in (-3,-1,3))
print(len(S),'sites, no exact triples, signed counts',sorted(counts.items()))
