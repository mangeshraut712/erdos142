from fractions import Fraction as F
from math import prod,ceil
from json import load
from itertools import combinations
data={(x['k'],x['N']):x for x in load(open('../certificates/interval_profile.json'))['runs']}
def primes(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,p))]
def C(n,k,t):
    return max(F(j)-F(val,t) for j,val in enumerate(data[k,n]['edges']))
def capacity(n,k,t,p):
    j,s=divmod(n,p)
    return (p-s)*C(j,k,t)+(s*C(j+1,k,t) if s else 0)
if not __debug__: raise ValueError()
checks=0
for k in (3,4,5):
    for n in range(2,27):
        P=primes(n)
        for p,q in combinations(P,2):
            assert capacity(n,k,1,p)*q>=capacity(n,k,1,q)*p
        for t in (1,2,3):
            for j in range(1,len(P)+1):
                s=P[:j]
                for H in range(1,32):
                    if prod(s)**t < n**H:break
                    x=C(n,k,H)
                    diff=[(capacity(n,k,t,p)-x)*t*H for p in s]
                    assert all(y.denominator==1 for y in diff)
                    assert prod(p**int(y) for p,y in zip(s,diff) if y>=0)>=prod(p**int(-y) for p,y in zip(s,diff) if y<0)
                    checks+=1
print('residue transfers',checks)
checks=0
for n in range(2,101):
    P=primes(n)
    for m in range(1,n+1):
        for J in (2,3,6,10):
            used=set()
            for j in range(1,J+1):
                for p in P:
                    if n*J<p*m*j*J<=n*(J+1):
                        assert p not in used
                        used.add(p)
                        assert (n+p-1)//p<=j*m
                        checks+=1
print('window endpoints',checks)
