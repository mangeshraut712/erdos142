#!/usr/bin/env python3
"""Direct rational tests of the lower bound in MINORANT.tex."""
from shannon_check import conv,law
from fractions import Fraction as F
from itertools import product
import json

def tv(p):
    return sum(abs(v-F(1,len(p))) for v in p)/2

if __name__=="__main__":
    count=sharp=0
    for n,i,j in product(range(3,18),range(4),range(4)):
        a=law(n,i);b=law(n,j)
        u=tv(a);v=tv(b);r=conv(a,b)
        assert sum(min(F(1,n),x) for x in a)==1-u
        for x,p in enumerate(r):
            lo=sum(min(1,n*y)*min(1,n*b[(x-k)%n]) for k,y in enumerate(a))/F(n)
            assert n*p>=lo>=1-u-v
            count+=1
            sharp+=int(n*p==1-u-v)
    for j in range(1,1001):
        assert 2*F(1,4)**j<=F(1,2)**j
    print(json.dumps(dict(status="passed",site_checks=count,equalities=sharp,block_bounds=1000),indent=2))
