"""Uniform rate on a set of sites, refined by arithmetic progression phases."""
from math import isqrt,comb
from cases import allsets
from catalog import bits
from collections import Counter
from fractions import Fraction as F
from critical import bounds
from itertools import combinations
from objective import terms
from phase import exact
def prime_factors(t):
    return [p for p in range(3,t+1,2) if t%p==0 and all(p%j for j in range(2,isqrt(p)+1))]
def measure(t,E,active,v,p):
    sig=Counter()
    for u,w in E.items():
        j=(u&active).bit_count()
        if not j:continue
        x,y,*_=bits(u)
        sig[0 if (x-y)%p==0 else j]+=w
    return sig
def profile(m,v,sig,p):
    den=p*(p-1)
    for a in range(1,(p+1)//2+1):
        pair=a*(a-1)
        c3=3*pair-2*((a-1)**2//4)
        z=a*(p-1)
        gain=z*(sig[0]+sig[1]+2*sig[2]+3*sig[3]-v*m)-pair*sig[2]-c3*sig[3]
        yield gain,den,a
def certify_independent_lower(active,E,fee,limit):
    # Prove cost >= limit at every rate by subdivision of cubic Bernstein coefficients.
    s=Counter()
    for u,w in E.items():s[(u&active).bit_count()]+=w
    # The gain is r(S) - r^2 (n2 + 3 n3) + r^3 n3. Prove limit minus gain >=0.
    a=sum(j*s[j] for j in s)-active.bit_count()*fee
    b=s[2]+3*s[3];c=s[3]
    def proof(ctrl,depth):
        if min(ctrl)>=0:return True
        if depth==0 or ctrl[0]<0 or ctrl[-1]<0:return False
        L,R=[],[]
        while ctrl:
            L.append(ctrl[0]);R.append(ctrl[-1])
            ctrl=[(x+y)/2 for x,y in zip(ctrl,ctrl[1:])]
        return proof(L,depth-1) and proof(R[::-1],depth-1)
    return proof([3*limit,3*limit-a,3*limit-2*a+b,3*(limit-a+b-c)],20)

def actual(Z,S,E,v):
    return sum(w for u,w in E.items() if u&Z)-Z.bit_count()*v
def check(B,n,t,E,W,v,e,full):
    scale=2*v.denominator
    fee=2*v.numerator
    weights=Counter({u:scale for u in E})
    for x in W:weights[x]+=scale//2
    ds=Counter()
    for x,w in weights.items():
        for i in bits(x):ds[i]+=w
    P=sum(1<<i for i in ds if ds[i]>fee)
    C=scale//2*len(W)
    L,H=bounds(2);lo=C-scale*e*H;hi=C-scale*e*L
    if lo<0:return 'below',()
    if not P:return 'inactive',()
    primes=prime_factors(t)
    if not primes:return 'noPrime',()
    best=None
    for p in primes:
        sig=measure(t,weights,P,fee,p)
        gain,den,a=max(profile(P.bit_count(),fee,sig,p))
        v0=(F(gain,den),p,a)
        if best is None or v0>best:best=v0
    gain,p,a=best
    if gain<=hi:return 'insufficient',()
    sep=certify_independent_lower(P,weights,fee,lo)
    # Exact enumeration over the same active set, independent of the profile.
    hits=[]
    for u in range(1,p):
        for c in range(p):
            z=sum(1<<i for i in bits(P) if (u*i+c)%p<a)
            hits.append((actual(z,P,weights,fee),z))
    assert sum(x for x,z in hits)==gain*p*(p-1)
    x,z=max(hits)
    out=(n,t,B,e,str(v),P,p,a,str(F(C,scale)),str((C-gain)/scale),str(F(C-x,scale)),z)
    return ('strict' if sep else 'improve'),out
def words(n,B):
    G=[[] for j in range(n)]
    for u in combinations(bits(B),3):
        mask=sum(1<<x for x in u)
        for y in u:
            d=abs(sum(u)-3*y)
            if 0<d<n:G[d].append(mask)
    return G
if __name__=='__main__':
    for full in [False,True]:
        stats=Counter();eg={};sep=[]
        for n,m,e,B,(v0,v,h,h1) in allsets(3):
            E,G=terms(n,B)
            if full:G=words(n,B)
            for t in range(1,n):
                name,result=check(B,n,t,E,G[t],v,e,full)
                stats[name]+=1
                if name=='strict':sep.append(result)
                if result:eg.setdefault(name,result)
        print('full',full,stats,flush=True)
        for y in eg.values():print('first',*y)
        for y in sep[:5]:print('separation',*y)
        if sep:print('last',*sep[-1])
