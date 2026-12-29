from itertools import permutations,product
from math import gcd
def ok(coefs):
    g=gcd(*coefs)
    if not g:return True
    A={sum(x*b for x,b in zip(coefs,bits))//g%16 for bits in product(range(2),repeat=4)}
    return all(not all((x+i*d)%16 in A for i in (1,2,3)) for x in A for d in range(1,16))
for order in permutations([(0,-3),(6,0),(2,-2),(-6,-6)]):
    offsets=[[2**i*v for v in (0,t,d,d+t)] for i,(d,t) in enumerate(order)]
    for shift in product(*[list(set(-x for x in row)) for row in offsets]):
        a=[[x+s for x in row] for row,s in zip(offsets,shift)]
        if all(ok(col) for col in zip(*a)):
            print(order,a);quit()
print('none')
