from itertools import combinations,product
from collections import Counter
from random import Random
m,s,j=8,2,3
rng=Random(142)
colors=(-2,-1,1,2)
lower=list(combinations(range(m),s))
upper=list(combinations(range(m),s+j))
for trial in range(100000):
    f={T:rng.choice(colors) for T in upper}
    if all({f[T] for T in upper if set(S)<=set(T)}==set(colors) for S in lower): break
else: raise ValueError('no coloring')
def encode(T,signs):
    return 9*sum(a*5**i for a,i in zip(signs,T))+f.get(T,0)
A={encode(T,z) for T in lower+upper for z in product((-1,1),repeat=len(T))}
assert len(A)==len(lower)*2**s+len(upper)*2**(s+j)
assert all(2*b-a not in A for a in A for b in A if a!=b)
counts=[]
for S in lower:
    for z in product((-1,1),repeat=s):
        b=encode(S,z)
        for c in colors:
            counts.append(sum(a<2*b+2*c-a and 2*b+2*c-a in A for a in A))
assert min(counts)>=2**(j-1)
print('sites',len(A),'exact nonconstant triples',0,'centers',len(lower)*2**s,'defects',tuple(2*c for c in colors),'minimum pair count',min(counts))
