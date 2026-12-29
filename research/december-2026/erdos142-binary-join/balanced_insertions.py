from itertools import combinations
from collections import Counter
q=17
A=[q*(30+z)+i for i,z in enumerate((0,10,0,14,0,10,0,14,0,10,0,14))]
primes=(5,7)
cap=2
edges=[]
for T in combinations(A,3):
    a,b,c=sorted(T)
    if a+c==2*b: edges.append(T)
bad={frozenset(p) for T in edges for p in combinations(T,2)}
records=[]
for p in primes:
    deg=Counter()
    for T in combinations(A,3):
        a,b,c=T
        if a%q+c%q!=2*(b%q) or len({(x//q)%(2*p) for x in T})!=1: continue
        if any(frozenset(e) in bad for e in combinations(T,2)) or max(deg[x] for x in T)>=cap: continue
        deg.update(T)
        h=a+c-2*b
        for x,delta in zip(T,(-h,h//2,-h)):
            pair=frozenset(T)-{x}
            assert x+delta not in A and delta%(q*p)==0
            records.append((x,x+delta,pair))
D=cap*len(primes)
assert records and len({(z,e) for x,z,e in records})==len(records)
assert max(Counter(e for x,z,e in records).values())<=3
assert max(Counter(y for x,z,e in records for y in e).values())<=2*D
checks=0
for mask in range(1<<len(A)):
    X={x for i,x in enumerate(A) if mask>>i&1}
    for P in [set()]+[{e} for _,_,e in records]:
        lost=Counter(z for _,z,e in records if e&X or e in P)
        assert sum(lost.values())<=2*D*len(X)+3*len(P)
        checks+=1
print(len(records),'records and',checks,'deletion/payment cases')
