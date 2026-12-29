from itertools import combinations
from math import comb
for n,k in [(8,3),(9,4),(10,5)]:
    edges=[frozenset(a+i*d for i in range(k)) for a in range(n) for d in range(1,n) if a+(k-1)*d<n]
    count=0
    for mask in range(1<<n):
        S=frozenset(x for x in range(n) if mask>>x&1)
        E=[e for e in edges if e<=S]
        for t in range(k,len(S)+1):
            total=sum(sum(e<=set(U) for e in E) for U in combinations(S,t))
            assert total==len(E)*comb(len(S)-k,t-k)
            count+=1
        for T in (1,2,3):
            X={x for x in S if sum(x in e for e in E)>T}
            assert len(X)*(T+1)<=k*len(E)
            assert all(sum(x in e and not e&X for e in E)<=T for x in S-X)
    print(n,k,count,'sampling identities and',3*(1<<n),'degree trims')
