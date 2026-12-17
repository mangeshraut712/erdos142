"""Exact verification for weighted_dyadic.tex. All tests use integer ratios."""
from fractions import Fraction as F
from math import comb, isqrt
from itertools import product
from collections import Counter
import json
assert __debug__

def expbound(t):
    assert 0<t<2
    terms=[F(1)]
    for i in range(1,36):
        terms.append(terms[-1]*t/i)
    total=sum(terms)
    return total,total+terms[-1]/17

def constants():
    t=F(18167,10000)
    el,eu=expbound(t/2)
    a,b=expbound(t)
    L=(1+el)*(1-1/a)/(2*t)
    H=(1+eu)*(1-1/b)/(2*t)
    unit=10**10
    c=8021347842
    assert (c-1)<L*unit<=H*unit<c
    y=F(unit-c,unit+c)
    log0=2*sum(y**(2*i+1)/(2*i+1) for i in range(16))
    log1=log0+2*y**33/(33*(1-y*y))
    p=isqrt(int(unit**2*8*log0))
    assert F(p,unit)**2<8*log0<=8*log1<F(p+1,unit)**2
    return [c-1,c,p,p+1]

def power(base,k):
    d=Counter({0:1})
    for _ in range(k):
        g=Counter()
        for i,v in d.items():
            for j,w in base.items():
                g[i+j]+=v*w
        d=g
    return d

def count(m,n):
    d=(2*m-1)*n
    small=power(dict.fromkeys(range(m),1),n)
    f=lambda x:sum(v for i,v in small.items() if 4*i<=x)
    D=sum(comb(n,j)*f(d-2*m*j) for j in range(n+1))
    q=Counter(4*k+2*m*j for k in range(m) for j in (0,1))
    D2=sum(v for i,v in power(q,n).items() if i<=d)
    assert D==D2
    A=0
    thresholds=0
    for j in range(n+1):
        L=A
        A+=comb(n,j)
        if L and 4*L>=2**n:break
        G=f(d-2*m*j)
        assert G*A<=D
        for h in set((4*L+1,min(2**n,4*A))):
            assert 4*L<h<=4*A
            upper=(2*D+h*G)*h//(h-2*L)
            assert upper<=12*D
            thresholds+=1
    return [m,n,D,thresholds]

def split_test(m,n):
    d=(2*m-1)*n
    cnt=0
    for a,b in product(range(n+1),repeat=2):
        t=min(a,b)
        # The only dangerous lower-bit weights are the least above budget.
        i=max(0,(d-2*m*a)//4+1)
        j=max(0,(d-2*m*b)//4+1)
        k=max(0,(d-2*m*t)//4+1)
        assert i+m*a+j+m*b+2*k>d
        cnt+=1
    return cnt

def grid_test(m,n):
    # Explicit small endpoint and center exponents. Check all projections.
    d=(2*m-1)*n
    lows=list(product(range(m),repeat=n))
    tops=list(product((0,1),repeat=n))
    B={(y,t) for y in lows for t in tops if 4*sum(y)+2*m*sum(t)<=d}
    assert len(B)==count(m,n)[2]
    k=0
    for j in range(n+1):
        c=[v for v in lows if 4*sum(v)+2*m*j<=d]
        a=[v for v in tops if sum(v)<=j]
        for t in product(c,a):
            assert t in B
            k+=1
    return k
print(json.dumps(dict(
  constants_1e10=constants(),
  projections=sum(grid_test(m,n) for m in (2,4,8) for n in range(1,5)),
  split_cases=sum(split_test(2**v,n) for v in range(9) for n in range(1,70)),
  count_cases=[count(m,n) for m in (1,2,4,8,16,32) for n in (1,2,3,5,8,13,21)]),
  indent=2,sort_keys=True))
