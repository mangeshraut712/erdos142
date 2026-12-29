"""Independent small-case checks of the finite ingredients of BA."""
from itertools import product, combinations
from fractions import Fraction
from collections import Counter
from math import comb
from pathlib import Path

counts=Counter()
for k in range(3,8):
    n=10
    edges=[set(range(x,x+k*d,d)) for d in range(1,n) for x in range(n-(k-1)*d)]
    masks=[set(i for i in range(n) if b>>i&1) for b in range(1<<n)]
    degrees=[max([0]+[sum(x in E and E<=Y for E in edges) for x in Y]) for Y in masks]
    for heights in [range(1,10),range(2,22,4),range(3,17,2)]:
        m=len(heights)
        r=max(len(Y) for Y,w in zip(masks,degrees) if not w and all(x<m for x in Y))
        for R in [1,2,4]:
            near={h:{(x,z) for x in range(n) for z in range(n)
                     if x!=z and abs(Fraction(z-x,h).numerator)<=R and Fraction(z-x,h).denominator<=R}
                  for h in heights}
            for Y,w in zip(masks,degrees):
                cost=sum(len({x for x,z in pairs if x in Y and z in Y}) for pairs in near.values())
                assert cost<=2*R**2*(1+(k-1)*w)*len(Y)*r
                counts['239']+=1
    for c in product([-1,1],repeat=k-2):
        u=[0,0]
        for v in c:u.append(2*u[-1]-u[-2]+v)
        assert max(map(abs,u))<=comb(k-1,2)
        R=k*max(k,comb(k-1,2))
        for h,d in [(1,3*R+1),(R+1,1),(R+1,-1),(1,0),(2,1)]:
            y=[i*d+h*u[i] for i in range(k)]
            forbidden=any(0<abs(t.numerator)<=R and t.denominator<=R for x,z in combinations(y,2)
                          for t in [Fraction(z-x,h)])
            if forbidden:
                counts['removed']+=1
                continue
            assert len(set(y))==k
            for lam in product([-1,0,1],repeat=k):
                if sum(lam):continue
                dot=lambda s:sum(a*b for a,b in zip(lam,s))
                assert (dot(y)==0)==(dot(range(k))==dot(u)==0)
                counts['240']+=1
                counts['nonzero_forced']+=int(any(lam) and not dot(y))
# Verify the two-copy cost by enumerating every common surviving source.
for k in range(3,7):
    for n in range(2,9):
        for mask in range(1<<n):
            A=[i for i in range(n) if mask>>i&1]
            def free(X):
                return not any(all(i+j*d in X for j in range(k)) for d in range(1,2*n+1) for i in X)
            if not free(A):continue
            for N in [2*n,2*n-1]:
                for h in range(1,2*n,2):
                    T={2*x for x in A}|{2*x+h for x in A if 2*x+h<N}
                    words=[]
                    for x in T:
                        for d in range(1,N,2):
                            if x+(k-1)*d>=N:break
                            if all(x+j*d in T for j in range(k)):
                                y=[(z-h*(z%2))//2 for z in [x+j*d for j in range(k)]]
                                assert all(y[i]+y[i+2]-2*y[i+1]==h*(-1)**(x+i) for i in range(k-2))
                                words.append(set(y))
                    used=set()
                    for W in words:
                        if W.isdisjoint(used):used.update(W)
                    U={x for x in T if (x-h*(x%2))//2 not in used}
                    assert free(U) and len(T)-len(U)<=2*len(used)
                    counts['two_copy']+=1
assert counts['nonzero_forced']>0
print(dict(counts))
# Enumerate binary words including repeats on every small free set and
# measure the number of heights and words incident to a fixed site pair.
for k in range(3,8):
    n=11
    sets=[set(i for i in range(n) if m>>i&1) for m in range(1<<n)]
    free_sets=[A for A in sets if not any(all(x+j*d in A for j in range(k)) for x in A for d in range(1,n))]
    heights=range(1,14,2)
    rank=max(len(A) for A in free_sets if all(x<len(heights) for x in A))
    words=[]
    for h,sgn,x,y in product(heights,[1,-1],range(n),range(n)):
        v=[x,y]
        for i in range(k-2):v.append(2*v[-1]-v[-2]+sgn*h*(-1)**i)
        if min(v)>=0 and max(v)<n:words.append((h,sgn,v))
    for A in free_sets:
        incidence=Counter()
        for h,sgn,v in words:
            if set(v)<=A:
                for i,j in combinations(range(k),2):
                    if v[i]!=v[j]:incidence[sgn,i,j,v[i],v[j]]+=1
        assert max(incidence.values(),default=0)<=rank
        counts['pair_group_'+str(k)]+=len(incidence)
print({k:v for k,v in counts.items() if 'pair_group' in k})
