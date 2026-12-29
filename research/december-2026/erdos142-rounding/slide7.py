"""Exact certificate for FO. Run with Python 3, no numerical optimizer."""
from fractions import Fraction as F
from itertools import combinations, product
from collections import Counter
k=7
A=[(i,j-i) for i,j in combinations(range(k),2)]
price=dict(zip(A,[6,10,7,8,5,7,7,14,7,8,5,13,21,7,8,13,14,7,7,10,6]))
grid={(i,d):frozenset(F(t-i,d) for t in range(k)) for i,d in A}
assert all(price[i,d]==price[k-1-i-d,d] for i,d in A)
def possible(a,b):
    i,d=a
    j,e=b
    if d==e:return abs(i-j)>=4
    return (d&-d)==(e&-e) or len(grid[a]&grid[b])==2
def subsets(L):
    if not L:
        yield ()
        return
    a=L[0]
    yield from subsets(L[1:])
    for S in subsets([b for b in L[1:] if possible(a,b)]):yield (a,)+S
costs=[]
unit=[]
for a in A:
    options=list(subsets([b for b in A if len(grid[a]&grid[b])==2]))
    costs.append(max(sum(price[b] for b in S) for S in options))
    unit.append(max(map(len,options)))
total=sum(F(v,price[a]) for a,v in zip(A,costs))
print('unit',sum(unit),'weighted numerators',costs,'sum',total,'with site charge',49+total)
assert sum(unit)==71 and total<61
# Check every occupancy mask of each index distance with half-unit masses.
tests=0
for d in range(1,k):
    positions=[a for a in A if a[1]==d]
    for w in product(range(3),repeat=len(positions)):
        if any(sum(w[j:j+4])>2 for j in range(len(w))):continue
        best=max(sum(price[b] for b in S) for S in subsets([a for a,v in zip(positions,w) if v]))
        assert sum(price[a]*v for a,v in zip(positions,w))<=2*best
        tests+=1
print('window tests',tests)
# Check the stride parity mismatch on every common normalized triple.
n=0
for a,b in combinations(A,2):
    common=sorted(grid[a]&grid[b])
    if len(common)<3 or (a[1]&-a[1])==(b[1]&-b[1]):continue
    step=common[1]-common[0]
    assert common[2]-common[1]==step
    x,y=step*a[1],step*b[1]
    assert x.denominator==y.denominator==1 and x%2!=y%2
    n+=1
print('unequal valuation exclusions',n)
