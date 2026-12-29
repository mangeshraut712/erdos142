from itertools import permutations,product
from fractions import Fraction as Q
for d in (1,2,3):
    rows=[(0,2*i+1,2*i+2) for i in range(d)]
    counts=[0]*d
    n=0
    for perm in permutations(range(2*d+1)):
        earlier=False
        for i,row in enumerate(rows):
            if min(row,key=perm.index)==0:
                counts[i]+=earlier
                earlier=True
        n+=1
    probs=[Q(x,n) for x in counts]
    assert probs==[0,Q(1,5),Q(9,35)][:d]
    print(d,n,probs,'coefficient',d-sum(probs))
for c,x,y,z in product(range(7),repeat=4):
    thresholds=range(1,7)
    cap=sum(t<=c for t in thresholds)
    local=sum(c<t<=c+3*x for t in thresholds)
    residual=sum(t>c+3*max(x,y,z) for t in thresholds)
    assert cap==c and local==min(6-c,3*x)
    assert residual<=max(0,6-c-x-y-z)
print('2401 threshold cases')
