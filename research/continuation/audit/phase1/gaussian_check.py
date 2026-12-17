#!/usr/bin/env python3
"""Exact arithmetic tests for GAUSSIAN_TRANSFER.tex.

All matrices are represented by lists of rows. Eigenvalues and dimensions in
the large-L theorem are not approximated numerically.
"""
from collections import Counter
from fractions import Fraction as R
from itertools import product
from math import gcd
from threshold_check import ln
import json

def dot(a,b):
    assert len(a)==len(b)
    return sum(x*y for x,y in zip(a,b))

def tr(A):
    return list(map(list,zip(*A)))

def scale(c,A):
    return [[c*x for x in row] for row in A]

def matmul(A,B):
    assert len(A[0])==len(B)
    return [[dot(r,c) for c in tr(B)] for r in A]

def mulvec(A,v):
    return [dot(row,v) for row in A]

def eye(n):
    return [[R(int(i==j)) for j in range(n)] for i in range(n)]

def add(A,B):
    return [[x+y for x,y in zip(r,s)] for r,s in zip(A,B)]

def vadd(a,b):
    return [x+y for x,y in zip(a,b)]

def vsub(a,b):
    return [x-y for x,y in zip(a,b)]

def gram(A):
    return matmul(A,tr(A))

def quad(A,v):
    return dot(v,mulvec(A,v))

def invert(A):
    n=len(A)
    assert all(len(r)==n for r in A)
    C=[list(map(R,row))+idrow for row,idrow in zip(A,eye(n))]
    d=R(1)
    for i in range(n):
        if C[i][i]==0:
            j=next(j for j in range(i+1,n) if C[j][i])
            C[i],C[j]=C[j],C[i]
            d=-d
        x=C[i][i]
        d*=x
        C[i]=[a/x for a in C[i]]
        for j in range(n):
            if j==i: continue
            v=C[j][i]
            C[j]=[b-v*a for a,b in zip(C[i],C[j])]
    assert [r[:n] for r in C]==eye(n)
    return d,[r[n:] for r in C]

def det(A):
    return invert(A)[0]

def inv(A):
    return invert(A)[1]

def extended_gcd(a,b):
    if b==0:
        return abs(a),1 if a>=0 else -1,0
    d,u,v=extended_gcd(b,a%b)
    return d,v,u-a//b*v

def cut(B,coeff):
    """Unimodular change of basis with first column equal to 1 under pairing."""
    n=len(coeff)
    assert len(B)==n>=2 and any(coeff)
    div=gcd(*coeff)
    z=[a//div for a in coeff]
    U=eye(n)
    for i in range(1,n):
        a,b=int(dot(U[0],z)),int(dot(U[i],z))
        if not(a or b):continue
        g,s,t=extended_gcd(a,b)
        target=[s*x+t*y for x,y in zip(U[0],U[i])]
        kernel=[-(b//g)*x+(a//g)*y for x,y in zip(U[0],U[i])]
        U[0],U[i]=target,kernel
    assert abs(det(U))==1 and mulvec(U,z)==[1]+[0]*(n-1)
    dual=mulvec(tr(B),mulvec(inv(gram(B)),z))
    assert mulvec(B,dual)==z
    C=matmul(U,B)
    assert mulvec(C,dual)==[1]+[0]*(n-1)
    assert det(gram(C[1:]))==det(gram(B))*dot(dual,dual)
    return C[1:],C[0]

def lifts():
    counts=Counter()
    for n,h,seed in product((1,2,3),(1,2,3),range(1,4)):
        B=[[R((seed+i)%3+1,5+i) if i==j else
               (R((i+j+seed)%7,11) if j>i else R(0))
              for j in range(n)] for i in range(n)]
        F=[[R(1+(i*seed+3*j)%11,13) for j in range(n)] for i in range(h)]
        M=17+seed
        lifted=[row+extra for row,extra in zip(B,scale(R(1,M),matmul(B,tr(F))))]
        lifted+=[[R(0)]*n+row for row in scale(R(1,M),eye(h))]
        assert det(lifted)==det(B)/M**h
        dual=tr(inv(lifted))
        dual0=tr(inv(B))
        expected=[row+[R(0)]*h for row in dual0]
        expected+=[[-x for x in row]+col for row,col in zip(F,scale(M,eye(h)))]
        assert dual==expected
        counts['lifted_bases']+=1
        # Independent chain of primitive cuts, including non-square intermediate bases.
        dropped=[]; C=lifted
        for j in range(h):
            coeff=[((j+1)*i+seed)%7-3 for i in range(len(C))]
            coeff[-1]=1+seed
            C,e=cut(C,coeff)
            dropped.append(e)
            counts['primitive_cuts']+=1
            P=matmul(tr(C),matmul(inv(gram(C)),C))
            assert matmul(P,P)==P and tr(P)==P
            proj=matmul(dropped,add(eye(n+h),scale(-1,P)))
            assert det(gram(lifted))==det(gram(C))*det(gram(proj))
            assert abs(det(C+dropped))==abs(det(lifted))
            counts['projection_volumes']+=1
    return counts

def cyclic_distance(i,n):
    return min(i%n,(-i)%n)

def witness(item,base,m,n,radius):
    for args in product(range(-m,m+1),repeat=len(base)):
        residual=dot(args,base)
        for k in range(1,m+1):
            z=residual+k*item
            if cyclic_distance(z,n)<=radius:
                return args+(k,), z
    return None

def choose_list(pool,m,n,radius):
    kept=[]; skipped=[]
    for item in pool:
        hit=witness(item,kept,m,n,radius)
        if hit is None:
            kept.append(item)
        else:
            skipped.append((item,hit))
    return kept,skipped

def polynomial(kept,n,m):
    # Product coefficients on the finite dual group.
    current={0:R(1)}
    for a in kept:
        coeff={0:R(1),1:R(1,8),-1:R(1,8)} if m==1 else {
             j:(R(1) if not j else R(m-abs(j),2*m)) for j in range(1-m,m)}
        nxt=Counter()
        for i,c in current.items():
            for j,d in coeff.items():
                nxt[(i+j*a)%n]+=c*d
        current=nxt
    return current

def lists():
    counts=Counter()
    for d,radius,m,reverse in product((9,15,23,27,33,45),(0,2),(2,3,5),(False,True)):
        n=3*d
        spectrum=[3*i for i in range(d)]
        if reverse:spectrum.reverse()
        primary,err=choose_list(spectrum,1,n,radius)
        short,reln=choose_list(primary,m,n,radius)
        assert len(primary)+len(err)==len(spectrum)
        for item,(rel,z) in err:
            assert rel[-1]==1 and max(map(abs,rel))<=1 and cyclic_distance(z,n)<=radius
            assert z==item+dot(rel[:-1],primary[:len(rel)-1])
            counts['signed_representations']+=1
        vectors=[]
        for i,(item,(rel,z)) in enumerate(reln):
            assert 1<=rel[-1]<=m and cyclic_distance(z,n)<=radius
            assert z==rel[-1]*item+dot(rel[:-1],short[:len(rel)-1])
            vectors.append(list(rel[:-1])+[0]*(len(short)+i-len(rel)+1)
                              +[rel[-1]]+[0]*(len(reln)-i-1))
            counts['independent_relations']+=1
        assert len(vectors)==len(primary)-len(short)
        if vectors:assert det(gram(vectors))>0
        for kept,degree in ((primary,1),(short,m)):
            coeff=polynomial(kept,n,degree)
            assert coeff[0]==1
            assert all(a==0 or cyclic_distance(a,n)>radius for a in coeff)
            # Uniform law on the annihilator subgroup of the spectrum.
            assert all(a%3==0 for a in coeff)
            multiplier=R(5,4) if degree==1 else R(m+1,2)
            assert sum(coeff.values())==multiplier**len(kept)
            # Jensen against uniform measure on all points.
            assert sum(coeff.values())<=d
            counts['riesz_products']+=1
        counts['spectrum_choices']+=1
    return counts

def parseval():
    trials=0
    for n,seed in product((3,5,7,8,11,16,21),range(1,6)):
        idx=range(n)
        p=[R(1+((i*seed)%5)) for i in idx]
        p=[a/sum(p) for a in p]
        f=[R(((i+1)**2+seed*i)%17-4,7) for i in idx]
        var=R(0)
        for i in idx:
            mean=sum(p[t]*f[(i+t)%n] for t in idx)
            var+=sum(p[t]*(f[(i+t)%n]-mean)**2 for t in idx)
        # Fourier multiplication as cyclic convolution of coefficient vectors.
        def squared(a,k):
            out=[R(0)]*n
            for i,j in product(idx,repeat=2):
                out[(k*(i-j))%n]+=a[i]*a[j]
            return out
        syms=[R(0)]*n
        for k in idx:
            A=squared(p,k); H=squared(f,k)
            for i in idx:
                syms[i]+=H[i]
                for j in idx:syms[(i+j)%n]-=H[i]*A[j]
        # Summing the roots of unity, exact for any n by mean-zero cancellation.
        def orbit_avg(g):
            return sum(syms[i] for i in idx if gcd(i,n)==g)/sum(1 for i in idx if gcd(i,n)==g)
        for i in idx:assert syms[i]==orbit_avg(gcd(i,n))
        def mobius(m):
            j=2; v=1
            while j*j<=m:
                if m%j==0:
                    v=-v; m//=j
                    if m%j==0:return 0
                j+=1
            return -v if m>1 else v
        actual=sum(orbit_avg(g)*mobius(n//g) for g in set(gcd(i,n) for i in idx))/n
        assert var==actual
        trials+=1
    return trials

def exponents():
    # Check the weakest polynomial margins symbolically via exponent comparisons.
    assert 2*100-150>30>16
    assert 2*4000-4000>30
    assert 12-75<=-60 and 12-2000<=-1900
    assert 2*130-200>40>20
    assert 12+12-100<-60
    assert R(3,16)*500>90
    assert 100+14-270<-100 and 130-270<-100
    assert 12-295<-270
    assert 295-100>=190
    assert ln(R(188,100))[0]/2-R(13,100)>R(1,10)
    return 10

def main():
    counts=lifts()+lists()
    counts['parseval_cases']=parseval()
    counts['polynomial_margins']=exponents()
    print(json.dumps(dict(status='passed',**counts),indent=2))

if __name__=='__main__':
    main()

