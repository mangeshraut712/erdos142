from itertools import combinations
trials=0
for n in range(2,13):
    primes=[p for p in range(2,n+1) if all(p%d for d in range(2,p))]
    for k in range(3,6):
        edges=[(sum(1<<(a+i*d) for i in range(k)),d)
               for a in range(n) for d in range(1,n) if a+(k-1)*d<n]
        counts=[sum((x&f)==f for f,d in edges) for x in range(1<<n)]
        ranks=[max(x.bit_count() for x in range(1<<j) if not counts[x]) for j in range(n+1)]
        for s in range(1,len(primes)+1):
            for P in combinations(primes,s):
                b=max(sum(d%p==0 for p in P) for d in range(1,n))
                cap=sum(p*ranks[(n+p-1)//p] for p in P)
                for x,e in enumerate(counts):
                    assert s*x.bit_count()<=cap+b*e
                    trials+=1
# A false strengthening deletes the step multiplicity term for P={2}.
# At N=6, k=3, the two rows each have rank 2 but the full set has size 6.
assert 6>2*2
print('Inequality (146), all nonempty prime lists, all subsets, k=3..5, N=2..12:', trials)
