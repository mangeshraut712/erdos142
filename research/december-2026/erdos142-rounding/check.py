"""Lifted rows, fractional schedules and breakpoint rounding; numerical checks."""
from itertools import combinations
from math import comb,expm1
from random import Random
from collections import defaultdict
import numpy as np
from scipy.optimize import linprog
rng=Random(142)
def rows(k,q):
    hs=[q,3*q,5*q]
    h=rng.choice(hs)
    A={(j-(j%2)*h)//2 for j in range(k)}
    def free(B):
        return not any(all(x+j*(y-x) in B for j in range(2,k)) for x,y in combinations(sorted(B),2))
    assert free(A)
    for _ in range(80):
        x=rng.randrange(-3*q,3*q)
        if all((x-y)%q for y in A) and free(A|{x}): A.add(x)
    R=set()
    for h in hs:
        src={2*x+i:x for x in A for i in (0,h)}
        for x,y in combinations(sorted(src),2):
            if (y-x)%2 and all(x+j*(y-x) in src for j in range(k)):
                r=tuple(sorted(src[x+j*(y-x)] for j in range(k)))
                assert len(set(r))==k
                assert abs(sum(1 if v%2 else -1 for v in r))<=(0,1,2,1)[k%4]
                R.add((h,r))
    return sorted(R)
def check(R,k,cap):
    D=defaultdict(set)
    for i,(h,r) in enumerate(R):
        if cap: D['c',h].add(i)
        for x in r:D['x',h,x].add(i)
        for p in combinations(r,2):D['p',p].add(i)
    keys=list(D)
    d=max(len(D[e]) for e in keys if e[0]=='p')
    assert d<=comb(k,2)
    H=sum(1/j for j in range(1,d+1))
    beta=(0,.5,1,.5)[k%4]
    width=abs(beta-int(cap))
    a=k/2+max(beta,int(cap))+(width/expm1(width/H) if width else H)
    cost=np.array([2 if e[0]=='c' else 1 for e in keys])
    mat=np.array([[int(i in D[e]) for e in keys] for i in range(len(R))])
    lp=linprog(cost,A_ub=-mat,b_ub=-np.ones(len(R)),bounds=(0,1),method='highs')
    assert lp.success
    # Mix the optimum with an interior feasible vector to exercise all resource types.
    weights=.8*lp.x+.2*np.ones(len(keys))/(k+comb(k,2)+int(cap))
    assert min(mat@weights)>=1-1e-8
    cuts={0,.5,1}
    for e,w in zip(keys,weights):
        if e[0]=='c':cuts.update([a*w/2,1-a*w/2])
        if e[0]=='x':cuts.add(a*w if e[-1]%2==0 else 1-a*w)
    cuts=sorted(x for x in cuts if 0<=x<=1)
    avg=0
    for l,r in zip(cuts,cuts[1:]):
        u=(l+r)/2
        left=set(range(len(R)))
        val=0
        for e,w,c in zip(keys,weights,cost):
            if e[0]=='p':continue
            z=1-abs(2*u-1) if e[0]=='c' else (u if e[-1]%2==0 else 1-u)
            if a*w>=z:
                val+=c
                left-=D[e]
        while left:
            pay=max((D[e]&left for e in keys if e[0]=='p'),key=len)
            assert pay
            val+=1
            left-=pay
        avg+=(r-l)*val
    assert avg<=a*(cost@weights)+1e-7
    return d,len(cuts)-1
for k in range(3,11):
    tests=nr=steps=peak=0
    for q in (17,19,23,29):
        for _ in range(4):
            R=rows(k,q)
            assert R
            for cap in (False,True):
                d,j=check(R,k,cap)
                tests+=1
                steps+=j
                peak=max(peak,d)
            nr+=len(R)
    print(k,tests,nr,peak,steps)
