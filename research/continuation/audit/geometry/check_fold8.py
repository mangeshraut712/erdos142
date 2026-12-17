"""Direct check of the tight grid construction for the planar calculation."""
from itertools import product
import json
assert __debug__
D=list(product(range(2),repeat=2))
def point(p,i,a):
    return tuple(p[q]+2*i[q]+4*a[q] for q in (0,1))
H={point(D[0],i,a) for i in D[:3] for a in [i,D[-1]]}
H.update(point(p,D[0],a) for p in D[1:] for a in D)
assert len(H)==18
def midpoint(x,y,z):
    return all((x[q]+z[q]-2*y[q])%8==0 for q in (0,1))
def nowrap(x,y,z):
    return all((x[q]%4)+(z[q]%4)==2*(y[q]%4) for q in (0,1))
count=0
for x,y,z in product(H,repeat=3):
    if midpoint(x,y,z):
        count+=1
        assert nowrap(x,y,z)
print(json.dumps({'points':len(H),'midpoint_triples':count},sort_keys=True))
