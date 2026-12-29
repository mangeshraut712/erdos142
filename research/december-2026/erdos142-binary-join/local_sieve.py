from itertools import combinations
from math import comb
for k in (3,4,5):
    for b in range(1,10):
        for z in [(i*i+i%3 for i in range(k)),range(k),range(k-1,-1,-1)]:
            z=list(z)
            y=[1+2*i for i in range(k)]
            P=101
            hits=[0]*comb(k,2)
            for a in range(P):
                for c in range(P):
                    keep=[4*((b*(a*r+c)+P*h)%(P*b))<P for r,h in zip(y,z)]
                    if all(keep):
                        assert all((x-2*y0+w)%b==0 for x,y0,w in zip(z,z[1:],z[2:]))
                    for j,(x,w) in enumerate(combinations(keep,2)):
                        hits[j]+=x*w
            assert all(h>0 for h in hits)
print('81 finite phase grids checked for the divisibility implication')
