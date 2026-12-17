"""Exact range enumeration for integral finite differences, exploratory."""
from fractions import Fraction as F
from math import gcd,prod,comb,lcm
from functools import lru_cache
from itertools import combinations
import numpy as np

@lru_cache(None)
def constraints(D,k):
    J=np.array([(0,)+I+(k-1,) for I in combinations(range(1,k-1),D)],dtype=np.int64)
    C=np.ones_like(J)
    for i in range(D+2):
        for j in range(D+2):
            if i!=j:C[:,i]*=J[:,i]-J[:,j]
    C=np.lcm.reduce(abs(C),axis=1)[:,None]//C
    C=C//np.gcd.reduce(abs(C),axis=1)[:,None]
    return J,C

def lift(U,D):
    z=[0]*(D+1)
    row=[(-1)**(D-j)*comb(D+1,j) for j in range(D+1)]
    for u in U:
        z.append(u+sum(a*b for a,b in zip(row,z[-D-1:])))
    return z

def allwords(D,k,w,show=0):
    u=(w.numerator*(1<<D)-1)//w.denominator
    G={():F(0)}
    for i in range(D+2,k+1):
        J,C=constraints(D,i)
        norm=C[:, -1]*0
        z=abs(C).sum(axis=1)//2
        B={}
        for V in G:
            for d in range(-u,u+1):
                U=V+(d,)
                if U[1:] not in G:continue
                x=np.array(lift(U,D),dtype=np.int64)
                vals=abs((C*x[J]).sum(axis=1))
                idx=(vals/z).argmax()
                theta=F(int(vals[idx]),int(z[idx]))
                if theta<w:
                    B[U]=max(G[V],G[U[1:]],theta)
        G=B
        if show and (i<15 or i%5==0):print(i,len(G),flush=True)
        if i>20 and len(C)>5000:constraints.cache_clear()
    return G
def period(w):
    for i in range(1,len(w)+1):
        if w[:-i]==w[i:] and not sum(w[:i]):return i
    return 1000

def powers(w):
    l=period(w)
    if l>=1000:return {1000}
    from cmath import exp,pi
    return {l//gcd(l,j) for j in range(l) if abs(sum(c*exp(2j*pi*j*i/l) for i,c in enumerate(w[:l])))>1.e-6}

def phi(q):return sum(gcd(j,q)==1 for j in range(q))
def layers(G,D,k,show=False):
    seen=set(); ok=F(1)
    for v,w in sorted(G.items(),key=lambda vw:vw[1]):
        extra=powers(v)-seen
        if not extra:continue
        seen.update(extra)
        deg=2*D+1+(D+1)*sum(phi(q) for q in seen)
        if show:print('threshold',w,'adds',extra,'degrees',deg,'example',v[:16])
        if deg>k:ok=w;break
    return ok
if __name__=='__main__':
 for D,k,w in [(2,16,F(1,2)),(2,32,F(3,5)),(4,18,F(1,8)),(4,24,F(1,8))]:
    print('Case',D,k,w,flush=True)
    G=allwords(D,k,w,1)
    print('final',len(G),layers(G,D,k,True),flush=True)
