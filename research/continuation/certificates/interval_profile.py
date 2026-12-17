#!/usr/bin/env python3
"""Independent zeta transform and ceiling tests for the full [N] profiles.
Run via interval_profile.sh. Uses NumPy only for fixed-width exact integer
transform. Bounded by 156 edges, so uint8 is enough. All final fractions exact.
"""
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path
from statistics import median
import json
import numpy as np
if not __debug__:
    raise RuntimeError("Assertions required")

N=26
DIR=Path(__file__).resolve().parent
REF=DIR.parent/"tmp"/"profile"/"counts.txt"
def ap(s):
    return len(set(y-x for x,y in zip(s,s[1:])))==1
def coeff(mask):
    return [i+1 for i in range(mask.bit_length()) if mask>>i & 1]
def bit_length(n):
    return (2*n-1).bit_length()
def eta_size(r,u):
    return r+(u.numerator*r +u.denominator-1)//u.denominator
def zeta(k):
    v=np.zeros(1<<N,dtype=np.uint8)
    for F in combinations(range(N),k):
        if ap(F):
            v[sum(1<<i for i in F)]=1
    total=int(v.sum())
    assert total==sum(N-d*(k-1) for d in range(1,1+(N-1)//(k-1)))<256
    for j in range(N):
        X=v.reshape(-1,2,1<<j)
        X[:,1,:]+=X[:,0,:]
    assert int(v[-1])==total
    return v
def analysis(k,T,sizes):
    v=zeta(k)
    result=[]
    stats=dict(crops=0,radii=0,finite_below=0,empty=0)
    for n in range(1,N+1):
        u=np.full(n+1,255,dtype=np.uint8)
        # Index = subset size, value = minimum number of APs.
        np.minimum.at(u,sizes[:1<<n],v[:1<<n])
        f=[int(x) for x in u]
        masks=[0]
        assert f==sorted(f) and f[-1]<255
        for j in range(1,n+1):
            edges,b=T[k,n,j]
            assert edges==f[j] and b<1<<n and b.bit_count()==j
            assert edges==sum(ap(S) for S in combinations(coeff(b),k))
            assert edges==int(v[b])
            masks.append(b)
        r=max(i for i,e in enumerate(f) if not e)
        b=bit_length(n); G=b**(4*(k-1)); H=(2**k)*G
        assert 2**(b-1)<2*n<=2**b
        for m in range(k,n+1):
            for i in range(k,m+1):
                assert f[i]*comb(m,k)<=f[m]*comb(i,k)
                stats["crops"]+=1
        for d in range(1,n+2):
            opt=max(j*d-e for j,e in enumerate(f))
            q=min(j for j,e in enumerate(f) if j*d-e==opt)
            B=coeff(masks[q])
            for a in range(1,n+1):
                degree=sum(ap(sorted((*X,a))) for X in combinations([x for x in B if x!=a],k-1))
                if a in B: assert degree<d
                else: assert degree>=d
            stats["radii"]+=1
        assert all(m*H-e<=n*H-f[n] for m,e in enumerate(f))
        tests=[]
        for eta in sorted({Fraction(1,8),Fraction(1,k-1),Fraction(1,2),Fraction(1)}):
            m=eta_size(r,eta)
            assert m-1 < (1+eta)*r<=m
            if m>n:
                tests.append([str(eta),m,"+infinity"]);stats["empty"]+=1
                continue
            J=Fraction(f[m],r*G)
            assert J < 2**k*eta
            tests.append([str(eta),m,str(J)])
            stats["finite_below"]+=1
        result.append(dict(N=n,k=k,r=r,b=b,G=G,edges=f,witness_masks=masks,
                           fixed_excesses=tests))
    return result,stats
def main():
    T={}
    for line in REF.read_text().splitlines():
        k,n,j,edge,b=map(int,line.split())
        assert (k,n,j) not in T
        T[k,n,j]=(edge,b)
    assert len(T)==3*N*(N+1)//2
    s=np.zeros(1<<N,dtype=np.uint8)
    for i in range(N):
        s[1<<i:2<<i]=1+s[:1<<i]
    assert int(s[-1])==N
    out={"mask_convention":"bit i denotes site i+1. Entries indexed by set size starting at zero.",
         "scope":"Exact finite [N], k=3,4,5 through N=26. No inference of a limiting failure.",
         "runs":[]}
    for k in range(3,6):
        run,stat=analysis(k,T,s)
        out["runs"].extend(run)
        print(k,stat,flush=True)
        print(run[-1]["r"],run[-1]["fixed_excesses"],flush=True)
    for j in (12,13,17,22):
        print(f"k=3, N=26, size={j}, edges={T[3,26,j][0]}, example={coeff(T[3,26,j][1])}")
    (REF.parent/"profile.json").write_text(json.dumps(out,sort_keys=True,indent=1)+"\n")
if __name__=='__main__':
    main()

