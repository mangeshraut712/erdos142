"""Exact finite checks of the universal pullback obstruction.

The sole enumeration used in its proof concerns nine positions for k=3.
Other entries are independent finite tests of definitions and examples.
"""
from fractions import Fraction as F
from itertools import combinations,product
from math import gcd
import json
assert __debug__
def completions(a,b):
    return set() if a==b else {2*a-b,(a+b)/2,2*b-a}
def rigid():
    seq={(F(0),F(1))}
    sizes=[1]
    for i in range(2,9):
        seq={t+(x,) for t in seq for x in set.intersection(
            *(completions(t[i-2*d],t[i-d]) for d in range(1,1+i//2)))}
        sizes.append(len(seq))
    assert sizes==[1,3,9,19,43,15,3,1]
    assert seq=={tuple(range(9))}
    return sizes
def proper(t):
    v=sorted(t)
    return v[1]>v[0] and all(x+y==2*z for x,z,y in zip(v,v[1:],v[2:]))
def words(n,k):
    return [tuple(a+d*j for j in range(k))
             for d in range(1,1+(n-1)//(k-1)) for a in range(n-(k-1)*d)]
def periodic():
    ntest=0
    for k in range(3,7):
      for q in range(2,10):
        edges={frozenset((a+j*d)%q for j in range(k)) for d in range(1,q) for a in range(q)}
        for n in (q+1,2*q,3*q+1,6*q+3):
          ap=words(n,k)
          for mask in range(2**q):
            U={i for i in range(q) if (mask>>i)&1}
            if any(S<=U for S in edges):continue
            degree=[0]*n
            for t in ap:
                if all(x%q in U for x in t):
                    assert (t[1]-t[0])%q==0
                    for i in t:degree[i]+=1
            assert max(degree)<=k*((n-1)//(q*(k-1)))
            ntest+=1
    return ntest
def bad():
    out={}
    for n,m in [(5,3),(6,3),(7,4),(8,4),(9,3),(9,4)]:
        ap=words(n,3)
        good={v for v in product(range(m),repeat=3) if proper(v)}
        least=min(sum((f[a],f[b],f[c]) not in good for a,b,c in ap)
                  for f in product(range(m),repeat=n))
        if n>=9:assert least>0
        out[f'{n},{m}']=least
    return out
if __name__=='__main__':
    print(json.dumps({'rigidity':rigid(),'periodic':periodic(),'bad':bad()},sort_keys=True,indent=2))
