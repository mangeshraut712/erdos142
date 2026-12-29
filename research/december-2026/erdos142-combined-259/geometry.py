from math import gcd, factorial
from random import Random
from itertools import combinations
from collections import Counter,defaultdict
from verify import completed, words
from pathlib import Path
stats=Counter()
def check(A,N,k,q,H):
    assert gcd(q,factorial((k-1)**2))==1
    assert len(set(x%q for x in A))==len(A)
    hist=defaultdict(list)
    ids=[]
    for t in H:
        for w in words(A,N,k,q*t):
            assert len(set(w))==k
            for i,j in combinations(range(k),2):hist[tuple(sorted((w[i],w[j])))].append((t,j-i))
            ids.append((t,w))
    for (t,w),(u,v) in combinations(ids,2):
        if t==u:continue
        shared=set(w)&set(v)
        assert len(shared)<=2
    for pair,L in hist.items():
        for (t,d),(u,e) in combinations(L,2):
            if t!=u:
                assert gcd(d,e)==1
                stats['different heights']+=1
        assert len({t for t,d in L if d%2==0})<=1
        assert len({t for t,d in L if d%2 and (3*d<=k or d==1)})<=2
        assert len(set(t for t,d in L))<=k
        stats['pairs']+=1
    stats['words']+=len(ids)
for path in ['triple.log','four.log']:
    for k,n,_,mask,*_ in completed('sample/'+path)[0]:
        for q in [5,7,11,13,17,19]:
            if gcd(q,factorial((k-1)**2))!=1:continue
            B=[x for x in range(n) if mask>>x&1]
            A=[x for x in B if sum(y%q==x%q for y in B)==1]
            check(A,2*n,k,q,range(1,n//q+1,2))
# For each prescribed distance, construct candidate words containing x,z.
# Prescribe a common signed difference z-x by CRT on coprime distances.
def make(k,q,d,i,x,Z,t):
    h=q*t
    for sign in (1,-1):
        num=2*Z+sign*(d%2)*h
        if num%d:continue
        step=num//d
        if step%2==0:continue
        w=tuple(x+(j*step-sign*(j%2)*h)//2 for j in range(-i,k-i))
        if min(w)>=0 and w[i+d]==x+Z:return w
for k in range(3,13):
    q=127
    for d,e in combinations(range(1,k),2):
        if gcd(d,e)>1:continue
        for i,j in [(0,k-1-e),(k-1-d,0)]:
            for Z in range(1,4*d*e+1):
                x=10*k*q
                a=make(k,q,d,i,x,Z,1)
                b=make(k,q,e,j,x,Z,3)
                if not a or not b:continue
                A=sorted(set(a+b))
                if len(A)!=len(set(y%q for y in A)):continue
                N=2*max(A)+3*q+2
                assert (a in words(A,N,k,q) or a[::-1] in words(A,N,k,q))
                assert (b in words(A,N,k,3*q) or b[::-1] in words(A,N,k,3*q))
                check(A,N,k,q,[1,3])
                stats['constructed']+=1
                break
print(stats)
