"""Exact tests for the derivative and folding arguments.

Each input is finite. The asymptotic assertions in jet_folding.tex need
the separate arguments in the paper. Only the standard library is used.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd, floor
from random import Random
import json

rng=Random(142121460)
count=Counter()
inf=10**9

def vp(n,p):
    if not n:return inf
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v

def hasse(A,j,t):
    return sum(a*comb(i,j)*t**(i-j) for i,a in enumerate(A) if i>=j)

def ball(A,p,c,h):
    w=[vp(hasse(A,i,c),p)+h*i for i in range(len(A))]
    v=min(w)
    assert v<inf
    return v,max(i for i,b in enumerate(w) if b==v)

def check_ball_tree(A,p,k):
    H=1
    while p**H<=k:H+=1
    d=len(A)-1
    a=min(vp(i*z,p) for i,z in enumerate(A) if i)
    assert p**a<=d
    B=[(i+1)*x//p**a for i,x in enumerate(A[1:])]
    assert min(vp(x,p) for x in B)==0
    m=[min(i for i in range(d) if hasse(B,i,c)%p) for c in range(p)]
    assert sum(m)<=d-1
    for c,j in enumerate(m):
        assert (j+1)*hasse(A,j+1,c)==p**a*hasse(B,j,c)
        assert vp(hasse(A,j+1,c),p)<=a
        count['derivative identities']+=1
    ball_values={}
    for h in range(H+1):
        width=p**h
        for c in range(min(k,width)):
            ball_values[h,c]=ball(B,p,c,h)
        if h==0: continue
        last=p**(h-1)
        for c in range(min(k,last)):
            val,degree=ball_values[h-1,c]
            child=[ball_values[h,x] for x in range(c,min(k,width),last)]
            assert all(v>=val for v,_ in child)
            assert sum(v-val for v,_ in child)<=degree
            assert sum(r for _,r in child)<=degree
            count['residue tree nodes']+=1
    final=[ball_values[H,t] for t in range(k)]
    assert sum(v for v,_ in final)<=d*sum(F(k,p**h)+1 for h in range(1,H+1))
    assert sum(r for _,r in final)<=d
    val=[vp(hasse(A,1,t),p) for t in range(k)]
    for t,(v,r) in enumerate(final):
        assert a+v<=val[t]
        if val[t]!=a+v:assert r>=1
        count['terminal valuations']+=1
    values=[hasse(A,0,t) for t in range(k)]
    for beta in (H+1,H+2,2*H+2,3*H+1):
        groups=defaultdict(list)
        for t in range(k):
            if val[t]+H<beta:
                groups[t%p,values[t]%p**beta].append(t)
        for (c,y),T in groups.items():
            assert len(T)<=a+m[c]+1
            if len(T)>1: count['nontrivial residue preimages']+=1
            P=[A[0]-y]+A[1:]
            assert ball(P,p,c,1)[1]<=a+m[c]+1
            for t in T:
                assert ball(P,p,t,H)[1]>=1
                count['terminal preimages']+=1

def check_half():
    for k,h in ((17,3),(24,4),(31,6)):
        for _ in range(40):
            V=sorted(rng.sample(range(k),(k+1)//2))
            for p in (2,3,5,7,13,17,37):
                pair=sum(2*vp(abs(x-y),p) for x,y in combinations(V,2))
                avg=F(pair,len(V)**2)
                assert avg<=F(8,p-1)
                # Average one row, then delete half the sample.
                best=None
                for _ in range(80):
                    B=sorted(rng.sample(V,2*h))
                    sums={t:sum(vp(t-u,p) for u in B if u!=t) for t in B}
                    total=sum(sums.values())
                    if best is None or total<best[0]:best=total,sums
                assert best[0]<=4*h*h*avg
                sums=best[1]
                good=sorted(sums,key=sums.get)[:h]
                assert all(sum(vp(t-u,p) for u in good if u!=t)<=4*h*avg for t in good)
                count['interpolation lists']+=1

def check_anchor():
    for n in range(1,12):
        for d in range(1,23):
            for h in range(1,17):
                vals=[F(i,n*d) for i in range(n*d)]
                phases={x*(n*h)%1 for x in vals}
                assert len(phases)==d//gcd(d,h)
                count['rational cosets']+=1
    for q in (3,5,8):
        for M in (2,3,6):
            for b in range(1,6):
                for i in range(100):
                    x=F(rng.randrange(-1000,1000),rng.randrange(1,80))
                    powers=[M**j for j in range(b+1)]
                    labels=[floor((x*powers[j]%1)*q*powers[b-j]) for j in range(b+1)]
                    for j in range(b):
                        assert labels[j]%(q*powers[b-j-1])==labels[j+1]
                        count['nested label identities']+=1

def check_chains():
    for b in range(1,8):
        # All chains with m0<=16 and consecutive factors tested at threshold 2.
        # Combinations with repetition enumerate weakly decreasing lists.
        from itertools import combinations_with_replacement
        for ms in combinations_with_replacement(range(1,17),b+1):
            if ms[-1]>2**b*ms[0]:continue
            assert any(2*x>=y for x,y in zip(ms,ms[1:]))
            count['partition chains']+=1

def main():
    for p in (2,3,5,7,11):
        for j in range(6):
            d=rng.randrange(2,16)
            A=[rng.randrange(-100,101) for _ in range(d)]+[1]
            check_ball_tree(A,p,54)
        for d in (p,2*p,p+1):
            # Sparse and inseparable reductions, many common targets.
            A=[0]*(d+1);A[d]=1
            check_ball_tree(A,p,46)
            A[1]=-1
            check_ball_tree(A,p,46)
        for b in (0,1,5,16):
            # (t-b)^2 has two branches in the same p-residue.
            check_ball_tree([b*b,-2*b,1],p,73)
    check_half()
    check_anchor()
    check_chains()
    assert count['nontrivial residue preimages']>5
    print(json.dumps(count,sort_keys=True,indent=2))

if __name__=='__main__':main()
