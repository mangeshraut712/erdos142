#!/usr/bin/env python3
"""Exact checks for sign_joint.tex and zero_sum.tex, without numerical logarithms."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod, comb
import json
if not __debug__: raise RuntimeError("Assertions required")
stats=Counter()
def Hpower(counts,T):
    """exp(T H(counts/sum(counts))) as a rational."""
    N=sum(counts.values())
    assert T%N==0
    return prod(F(N,c)**(T*c//N) for c in counts.values() if c)
def law(P,j,r):
    return Counter(((i+r*i*i+1)%P,(i*i+j*i+r)%P) for i in range(4))
def two(P,r,j,k):
    w=law(P,r,j)
    v=law(P,j,k)
    outp,outm,last,prefix=Counter(),Counter(),Counter(),Counter()
    for (u,a),n in w.items():
        for (t,b),m in v.items():
            z=(u+t)%P
            prefix[z]+=m*n
            outp[z,(a+b)%P]+=m*n
            outm[z,(a-b)%P]+=m*n
    for (t,b),m in v.items(): last[b]+=m
    T=16
    assert Hpower(outp,T)*Hpower(outm,T)*P**T>=(
        Hpower(prefix,T)**2*Hpower(w,T)*Hpower(last,T))
    stats['sign_entropies']+=1
def coupling(P,r,j,k):
    p=law(P,r,j)
    W=Counter((i+k*i*i)%P for i in range(3))
    R,U=Counter(),Counter()
    for (a,b),u in p.items():
        R[(a-b)%P]+=u
        for (c,d),v in p.items():
            for w,z in W.items(): U[(w+a+d)%P]+=u*v*z
    T=48
    assert Hpower(U,T)**2>=Hpower(W,T)*Hpower(R,T)
    for q in range(P):
        inner=F()
        for (a,b),u in p.items():
            for z in range(P):
                inner+=F(u*U[(z+a)%P]*U[(z+b+q)%P],R[(a-b)%P])
        assert inner<=T*T
        stats['gibbs_majorants']+=1
    stats['difference_couplings']+=1
def horizons():
    for d in range(1,17):
        for t in range(1,32*d):
            if d>1:
                assert comb(t+d-1,d-1)==comb(t+d-2,d-2)+comb(t+d-2,d-1)
                assert 2*(2**d-1)==2*(2**(d-1)-1)+(2**d-1)+1
            if t>=16*d:
                assert comb(t+d-1,d-1)**2<=2**t
                stats['horizons']+=1
def zrole(P):
    def coords(u,v):
        return u%P,v%P,(-u-v)%P
    points=[coords(i,j) for i,j in product(range(P),repeat=2)]
    assert len(set(coords(2*i-j,2*j-i) for i,j in product(range(P),repeat=2)))==P*P
    for e,f in product(points,repeat=2):
        z=tuple((-a-b)%P for a,b in zip([e[0],e[2],e[1]],[f[2],f[1],f[0]]))
        d=tuple((x+y-z1)%P for x,y,z1 in zip(e,f,z))
        assert d==coords(2*e[0]-f[1],2*f[1]-e[0])
        stats['role_maps']+=1
def colors(k,n):
    rows=[tuple(range(a,a+k*d,d)) for d in range(1,n) for a in range(n-(k-1)*d)]
    D=max(sum(i in e for e in rows) for i in range(n))
    M=len(rows)
    pairs=Counter()
    C0,C1=Counter(),Counter()
    for mask in range(2**n):
        U=[e for e in rows if all(mask>>x&1 for x in e)]
        V=[e for e in rows if all(not(mask>>x&1) for x in e)]
        C0[len(U)]+=1
        C1[len(V)]+=1
        pairs.update(product(U,V))
    for u,v in product(rows,repeat=2):
        if set(u).isdisjoint(v): assert pairs[u,v]==2**(n-2*k)
        else: assert pairs[u,v]==0
        stats['color_pairs']+=1
    for c in (C0,C1):
        S=sum(i*j for i,j in c.items())
        assert S*2**k==M*2**n
        assert sum((i*2**k-M)**2*j for i,j in c.items())<=2**(n+2*k)*k*D*M
        stats['color_moments']+=1
def sign_tables():
    P=5
    vectors=list(product(range(P),repeat=2))
    for a,b in product(range(P),repeat=2):
        for ax,ay in [(1,2),(2,1),(3,4),(4,3)]:
            A=Counter((x,(ax*x+a)%P) for x in range(P))
            B=Counter((x,(ay*x+b)%P) for x in range(P))
            C=Counter(((x+u)%P,(y+v)%P) for x,y in A for u,v in B)
            assert all(C[t]==1 for t in vectors)
            stats['exact_mixed_targets']+=len(C)
if __name__=='__main__':
    for P in [3,5,7,11]:
        for r,j,k in product(range(5),repeat=3):
            two(P,r,j,k)
            coupling(P,r,j,k)
        if P>3: zrole(P)
    horizons()
    sign_tables()
    for k in [3,4,5]:
        for n in range(2*k,12): colors(k,n)
    print(json.dumps(dict(status="passed",**stats),indent=2,sort_keys=True))
