from itertools import product
from fractions import Fraction
# Count ordered 6-tuples without a singleton component on the path.
for n in range(1,8):
    counts=[0]*4
    for tup in product(range(n),repeat=6):
        labels=sorted(tup)
        sizes=[1]
        for x,y in zip(labels,labels[1:]):
            if y-x<=1: sizes[-1]+=1
            else: sizes.append(1)
        if min(sizes)>1:
            counts[len(sizes)]+=1
    assert sum(counts)<=2**15*(3*n)**3
    print(n,counts[1:])
