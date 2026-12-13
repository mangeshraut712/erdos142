"""Certify bijective logarithms by trial division and all restricted products.
The integer rows contain one value per prime in ascending order, with the
length of the logarithm in the first column. No primality oracle is used.
"""
import sys
from pathlib import Path
import math
from fractions import Fraction as R
assert __debug__
def validate(path):
    rows={}
    tests=0
    for row in Path(path).read_text().splitlines():
        m,*values=map(int,row.split())
        assert 2<=m<=600 and m not in rows
        assert all(0<x<m for x in values)
        primes=[p for p in range(2,m+1) if not any(p%t==0 for t in range(2,math.isqrt(p)+1))]
        assert len(primes)==len(values)
        val=dict(zip(primes,values))
        log={1:0}
        for n in range(2,m+1):
            p=next(p for p in primes if n%p==0)
            log[n]=(log[n//p]+val[p])%m
        assert sorted(log.values())==list(range(m))
        for x in log:
            for y in range(1,m//x+1):
                assert log[x*y]==(log[x]+log[y])%m
                tests+=1
        rows[m]=log
    return rows,tests
def trig():
    for h in range(1,420):
        a=[0,*range(1,h+1),*range(h+1,0,-1),0]
        A=sum(x*x for x in a)
        B=sum(x*y for x,y in zip(a,a[1:]))
        assert A==(h+1)*(2*h*h+4*h+3)//3
        assert A-B==h+1
        assert R(A-B,A)<=R(2,(h+1)**2)
        assert R(sum(a)**2,A)<=2*h+1
    print("Triangular coefficient identities",419)
if __name__=='__main__':
    logs,tests=validate(Path(__file__).with_name('logarithms.txt'))
    assert sorted(logs)==list(range(2,195))
    print("Logarithm lengths",min(logs),max(logs),"maps",len(logs),"product tests",tests)
    trig()
