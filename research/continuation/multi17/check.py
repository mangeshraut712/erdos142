import math
from fractions import Fraction as F
from itertools import combinations
from collections import Counter
import numpy as np
assert __debug__

def triples(U):
    return [(x,y,2*y-x) for x,y in combinations(sorted(U),2) if 2*y-x in U]
def all_match(n):
    E=triples(set(range(n)))
    def rec(U,j,s):
        if s: yield U
        for i in range(j,len(E)):
            if U.isdisjoint(E[i]):
                V=U.union(E[i])
                if len(triples(V))==s+1:yield from rec(V,i+1,s+1)
    yield from rec(set(),0,0)
cnt=0
for n in range(4,16):
    for U in all_match(n):
        for Q in range(2,n+1):
            if n%Q:continue
            m=n//Q
            r=next(j for j in range(m,-1,-1) if any(not triples(set(A)) for A in combinations(range(m),j)))
            for d in range(1,n):
                for x in range(n):
                    S=U.intersection(range(x,min(x+m*d,n),d))
                    assert len(S)-len(triples(S))<=r
                    assert 2*len(S)<=3*r
                    cnt+=1
print('row checks',cnt)

# Affinity loss. Exact rational verification of the squared
# binary inequality using (sqrt(uv)+sqrt((1-u)(1-v)))^2 <= 1-(u-v)^2.
R=sorted({F(i,n) for n in range(1,31) for i in range(n+1)})
for u in R:
    for v in R:
        a=u*v; b=(1-u)*(1-v); t=1-(u-v)**2-a-b
        assert t>=0 and t*t>=4*a*b
print('binary inequalities',len(R)**2)

def simulate(n,U):
    z=len(U)
    p=next(i for i in range(2*n+1,4*n) if all(i%j for j in range(2,math.isqrt(i)+1)))
    x=np.arange(n,dtype=np.int64)
    A=np.zeros(n,dtype=np.int64)
    A[list(U)]=1
    ids=np.zeros(n,dtype=np.int64)
    last=1.
    first=None
    for i in range(101):
        av=np.bincount(ids,weights=A).astype(np.int64)
        bv=np.bincount(ids)
        common=np.minimum(n*av,z*bv)
        H=np.sqrt(av*bv/(z*n)).sum()
        if i:
            assert last-H+1e-11>=move**2/2
        if 20*int(common.sum())<n*z:
            keep=(av*n>bv*z)[ids]
            assert 20*int((A[~keep].sum()*n+keep.sum()*z))<n*z
            print('adaptive',n,z,i,first,int(keep.sum()),int(A[keep].sum()))
            return
        last=H
        w=common[ids]/(n*z)
        f=A*w/np.maximum(1,av[ids])
        g=w/bv[ids]
        G=np.fft.fft(f-g,p)
        a=int(np.argmax(abs(G[1:])))+1
        phase=(a*x)%p
        # Select the interval with maximal residual sum via cyclic prefix minima.
        arr=np.zeros(p)
        arr[phase]=f-g
        pre=np.cumsum(np.r_[0,arr])
        lo,hi=int(np.argmin(pre)),int(np.argmax(pre))
        choice=((phase-lo)%p)<((hi-lo)%p)
        move=float((f-g)[choice].sum())
        assert move+1e-11>=abs(G[a])/2 and move>1e-12
        if i==0:first=int(choice.sum())
        ids=np.unique(2*ids+choice,return_inverse=True)[1].reshape(-1)
    raise AssertionError('too many tests')

for d in (8,9,10):
    A=[0]
    for _ in range(d):A=A+[t+3**_ for t in A]
    n=5*(max(A)+1)
    simulate(n,{5*t+j for t in A for j in range(3)})
# Direct check of the b-step construction on small free inputs
cnt=0
for b in (2,4,6,8):
    for t in range(1,13//b+1):
        for mask in range(1<<(b*t)):
            A={i for i in range(b*t) if (mask>>i)&1}
            if triples(A):continue
            V={5*b*(a//b)+a%b for a in A if 2*(a%b)<b}
            U={x+i*b for x in V for i in range(3)}
            assert len(U)==3*len(V)
            assert set(triples(U))=={(x,x+b,x+2*b) for x in V}
            cnt+=1
print('digit constructions',cnt)
# Count runs and verify joint movement inequality for all Boolean unions of two tests.
trials=0
for p in (7,11,13):
    n=p-1
    for a in range(1,p):
        for b in range(1,p):
            labels=[int(a*x%p<p//2)+2*int((b*x+2)%p<p//3) for x in range(n)]
            for stride in range(1,n):
                bound=stride+sum(min(t*stride%p,-t*stride%p) for t in (a,b))
                for mask in range(16):
                    S={x for x,i in enumerate(labels) if mask>>i&1}
                    runs=sum(x-stride not in S for x in S)
                    assert runs<=bound
                    trials+=1
print('joint run checks',trials)
# On two smaller examples even full separation cannot reduce overlap below rho.
for d in (6,7):
    n=5*((3**d-1)//2+1)
    assert 20*3*2**d>=n
print('finite density obstruction',2)
