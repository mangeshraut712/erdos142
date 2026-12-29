from fractions import Fraction as Q
from itertools import permutations,product
from collections import Counter
n=9
m=3
blocks=[list(range(i,n,3)) for i in range(3)]
def sets():
    for mask in range(1<<n):
        yield frozenset(i for i in range(n) if mask>>i&1)
def free(S,k):
    return not any(all(a+i*d in S for i in range(k)) for a in S for d in range(1,1+n//(k-1)))
cases=0
for k in (3,4):
    F=[S for S in sets() if free(S,k)]
    rank={U:max(len(S&U) for S in F) for U in sets()}
    for j in range(1,m+1):
        p=Q(j,m)
        counts=Counter(frozenset(x for row in rows for x in row[:j]) for rows in product(*(permutations(B) for B in blocks)))
        z=Q(1,2)
        moment=sum(c*(1+z)**rank[U] for U,c in counts.items())/sum(counts.values())
        assert moment<=sum((p*z)**len(S) for S in F)
        for S in sets():
            assert Q(sum(c for U,c in counts.items() if S<=U),sum(counts.values()))<=p**len(S)
            cases+=1
print(cases,'containment inequalities and 6 moment bounds')
