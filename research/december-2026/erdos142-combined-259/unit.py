from verify import *
from math import gcd
from functools import reduce
examples={}
for path in ['triple.log','four.log']:
    data,b=completed(path)
    for k,n,q,mask,*_ in data:
        A=[x for x in range(n) if mask>>x&1]
        for N in [2*n,2*n-1]:
            shared=defaultdict(list)
            for h in range(1,n,2):
                W=words(A,N,k,h)
                if not W:continue
                stats[k,'height']+=1
                core=set.intersection(*(set(w) for w in W))
                if len(core)<2:continue
                for p in combinations(sorted(core),2):shared[p].append(h)
            for p,H in shared.items():
                if len(H)<2:continue
                for a,b in combinations(H,2):
                    W1,W2=words(A,N,k,a),words(A,N,k,b)
                    dist=all(len(set(w))==k for w in W1|W2)
                    q=gcd(a,b)
                    single=len({x%q for x in A})==len(A)
                    key=(k,dist,q>=k,single)
                    stats[key]+=1
                    if key not in examples:examples[key]=(A,N,p,a,b,sorted(W1),sorted(W2))
for key,v in examples.items():print(key,v)
print(stats)
