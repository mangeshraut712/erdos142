"""Exact arithmetic checks for gradient_obstruction.tex.

This checks finite inequalities and small grid cases. The packing,
smoothing, averaging and asymptotic estimates remain on paper.
"""
from fractions import Fraction as F
from math import isqrt
from itertools import product
import json
assert __debug__

def logs(x,n=24):
    z=(x-F(1))/(x+1)
    assert 0<z<1
    s=2*sum(z**(2*j+1)/(2*j+1) for j in range(n))
    return s,s+2*z**(2*n+1)/((2*n+1)*(1-z*z))

def coefficient(x):
    lo,hi=logs(x)
    a=isqrt((8*lo*10**20)//1)
    assert a*a<8*lo*10**20<=8*hi*10**20<(a+1)**2
    return a,a+1

def polynomial(*terms):
    # p(t) = sum_j a_j t^j is positive on 0<t<=1 by factoring
    # the least exponent and retaining the negative tail at t=1.
    j,c=terms[0]
    assert c>0 and all(k>=j for k,a in terms)
    lower=c+sum(min(a,0) for k,a in terms[1:])
    assert lower>0
    return str(lower)

def constants():
    # t=d^(-1/2). Use M R <= 10^(-4) t^12, true eventually.
    c=F(1,100) # times t^8
    r=F(1,10000) # times t^12
    m=F(1,100) # R t^2
    eps=c*m/(4*1000) # epsilon_0 = eps R t^10
    assert eps<1 and 0<c<1
    assert 2*eps/10+18*m<1 # all perturbations
    assert F(18,1000)+F(1,100)<F(1,2)
    assert F(2)*(1+F(1,2)+F(1,100)+F(2,10))<F(1000,4)
    assert F(1,1000**2)<F(1,4)
    assert 35**2<2**11
    return dict(
      common=polynomial((3,F(1,2)),(6,-F(1,10)),(7,-3*c),(8,-2*c)),
      chord=polynomial((6,F(1,16)),(12,-F(202,100)*r),(12,-2*r),(8,-c)),
      minimizer=polynomial((2,F(1,2)),(12,-2*r/100),(12,-2*r)),
      half_grid=polynomial((2,F(1,4)),(11,-r)))

def fold_tests():
    count=[0,0]
    for m in range(1,258,2):
        assert m%2
        count[0]+=1
        for k in range(2,11):
            q=1<<k
            for h in range(q):
                if 2*h%q:
                    assert (2*m*h)%q
                    count[1]+=1
    return count

def sign_tests():
    # Rank estimate tested at all nonzero small triples and simple
    # collections of component values including equal endpoints.
    count=0
    for l,m,r in product(range(-4,5),repeat=3):
        if (l,m,r)==(0,0,0):continue
        for p,q,a,b in product((1,2,5),repeat=4):
            # Left/right chord components p, -q. Common signs a,b.
            terms=[]
            for x,z in [(p,-q),(a,b)]:
                u=l*x+r*x-2*m*z
                v=r*x-l*x
                terms.extend((u,v))
            assert sum(t*t for t in terms)*6>=l*l+4*m*m+r*r
            count+=1
    return count

if __name__=='__main__':
    print(json.dumps(dict(odd_1e10=coefficient(F(2)),
        even_1e10=coefficient(F(1000000,833845)),
        margins=constants(), grid_cases=fold_tests(), rank_cases=sign_tests()),
          indent=2,sort_keys=True))
