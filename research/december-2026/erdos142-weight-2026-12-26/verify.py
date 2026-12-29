from fractions import Fraction as F
from math import ceil, isqrt
from functools import lru_cache
@lru_cache(None)
def scores(n,k):
    edges=[sum(1<<(a+i*d) for i in range(k)) for d in range(1,n) for a in range(n-(k-1)*d)]
    return set((x.bit_count(),sum(x&y==y for y in edges)) for x in range(1<<n))
@lru_cache(None)
def C(n,k,v):
    return max(m-e/F(v) for m,e in scores(n,k))
def primes(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,isqrt(p)+1))]
checks=positive=0
for N in range(2,151):
 for n in range(2,N+1):
  Q=F(N,n)
  for eps in map(F,['1/2','1/3','2/7','1/8','3/4']):
   for p in primes(N):
    count=int(p<=eps*Q)+sum(Q/j<p<=(1+eps)*Q/j for j in range(1,int(1/eps)+1))
    assert count<=1
    if count:
     assert p*ceil(Q/p)<=(1+eps)*Q
     checks+=1
     positive+=p>eps*Q
print('prime inclusions',checks,'beyond initial segment',positive)
tests=hits=extra=0
for k in range(3,6):
 for N in range(k,17):
  for H in (5,64,524288):
   U=C(N,k,H)
   delta=U-C(N,k,1)
   if delta<=0: continue
   for t in (2,5,H):
    for v in (3,H):
     for p in primes(N):
      J=sum(C(len(range(i,N,p)),k,F(v,t)) for i in range(p))
      for n in range(2,N+1):
       Q=F(N,n)
       assert J<=p*ceil(Q/p)*C(n,k,F(v,t))
       tests+=1
       for eps in (F(1,20),F(1,8),F(1,4)):
        if (1+eps)*Q*C(n,k,F(v,t))>=C(N,k,v)-delta/10: continue
        if p<=eps*Q or any(Q/j<p<=(1+eps)*Q/j for j in range(1,int(1/eps)+1)):
         assert J<C(N,k,v)-delta/10
         hits+=1
         extra+=p>eps*Q
print('actual partition bounds',tests,'strict qualifications',hits,'beyond initial segment',extra)
# Test the integer step argument at rational densities, independent of the ramp formula.
tests=pos=0
for n in (33,65,101,257,511,1000,4097):
 for h in (32,34,64,100):
  if h>=n:continue
  for alpha in (F(1),F(7,8),F(16,h)):
   def A(l,s):
    return int((l-2*s)*alpha) if h*s<l else 0
   m=ceil(n*alpha)
   e=sum(A(n,s) for s in range(1,ceil(F(n,h))))
   assert 4*h*e>=n*m
   for q in range(2,n+1):
    u,b=divmod(n,q)
    eq=0
    for s in range(1,2+n//(q*h)):
     lhs=(q-b)*A(u,s)+b*A(u+1,s)
     assert lhs<=A(n,q*s)
     tests+=1
     pos+=lhs>0
     eq+=A(n,q*s)
    assert q*eq<=e
print('step comparisons',tests,'positive child counts',pos)
