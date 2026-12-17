#!/usr/bin/env python3
"""Finite and rational checks of ODD.tex and the shifted scales."""
from fractions import Fraction as R
from itertools import product
from math import prod
from collections import Counter
import json
from threshold_check import ln
from predictive_check import normalize,expectation

def finite_cases(n,seed):
    idx=range(n)
    P=normalize([1+(seed*y+1)%7 for y in idx])
    T=normalize([1+(seed+2*t)%5 for t in idx])
    X=normalize([1+(seed*x+3)%5 for x in idx])
    F=[R(1+(seed*y*y+3*y+1)%13,3) for y in idx]
    def Q(p,x):
        return expectation(p,lambda i:F[(x+i)%n])
    def B(p,t):
        return expectation(X,lambda x:Q(p,x+t)**2)
    def pair(v):
        return sum(P[i]*P[j]*v(i,j) for i,j in product(idx,repeat=2))
    def kernel(t,i,j):
        return expectation(X,lambda x:F[(x+t+i)%n]*F[(x+t+j)%n])
    counts=Counter()
    total_pos=total_neg=R(0)
    meanB=expectation(T,lambda t:B(P,t))
    for t in idx:
        b=B(P,t)
        Z=[[kernel(t,i,j) for j in idx] for i in idx]
        assert pair(lambda i,j:Z[i][j])==b
        p=[expectation(P,lambda j:Z[i][j]) for i in idx]
        total_pos+=T[t]*expectation(P,lambda i:max(p[i]/meanB-1,0))
        total_neg+=T[t]*expectation(P,lambda i:max(1-p[i]/meanB,0))
        # Use the largest fixed-t comparison on the numerical good set.
        V=[[Z[i][j]/b for j in idx] for i in idx]
        G=[i for i in idx if p[i]/b>=R(99,100)]
        K=[[(Z[i][j]-p[i]-p[j]+b)/b for j in idx] for i in idx]
        u=[[F[(x+t+i)%n]-Q(P,x+t) for x in idx] for i in idx]
        for i,j in product(idx,repeat=2):
            assert K[i][j]==expectation(X,lambda x:u[i][x]*u[j][x])/b
        for i,j in product(G,repeat=2):
            assert max(K[i][j],0)<=max(V[i][j]-1,0)+R(21,1000)
            if V[i][j]<R(1,2):
                assert K[i][j]<-R(2,5)
        a=sum(P[i] for i in idx if p[i]>b)
        if a:
            A=normalize([P[i] if p[i]>b else 0 for i in idx])
            cross=expectation(A,lambda i:p[i])
            assert cross*cross<=b*B(A,t)
            assert expectation(P,lambda i:max(p[i]/b-1,0))==a*(cross/b-1)
            counts['row_comparisons']+=1
        for h in (1,3,5,11):
            pos=sum(P[i]*P[j]*max(K[i][j],0)**h for i,j in product(G,repeat=2))
            neg=sum(P[i]*P[j]*max(-K[i][j],0)**h for i,j in product(G,repeat=2))
            assert 0<=neg<=pos
            counts['odd_comparisons']+=1
            if n<=4 and h<=3:
                tensor=sum(prod(X[x] for x in xs)*sum(
                    P[i]*prod(u[i][x] for x in xs) for i in G)**2
                    for xs in product(idx,repeat=h))/b**h
                assert tensor==pos-neg
                counts['tensor_expansions']+=1
        if n<=4:
            for j in (1,2,3,4):
                expected=prior=R(0)
                for xs in product(idx,repeat=j-1):
                    W=[P[i]*prod(F[(x+i+t)%n] for x in xs) for i in idx]
                    scale=prod(X[x] for x in xs)*sum(W)**2
                    expected+=scale*B(normalize(W),t)
                    prior+=scale
                assert expected==pair(lambda i,k:Z[i][k]**j)
                assert prior==pair(lambda i,k:Z[i][k]**(j-1))
                counts['power_lifts']+=1
    assert total_pos==total_neg
    # Coupled labels with conditional weights summing exactly to one.
    base=[[T[t]*P[y] for y in idx] for t in idx]
    restored=[[R(0)]*n for _ in idx]
    exy=ex2=ey2=ea2=eya=var=retained=predloss=R(0)
    for sign in (-1,1):
        joint=[[base[t][y]*(1+sign*R(((t+y+seed)%n)-n//2,n))/2
                for y in idx] for t in idx]
        mass=sum(map(sum,joint))
        sigma=normalize(list(map(sum,joint)))
        pt=[normalize(row) for row in joint]
        for t,y in product(idx,repeat=2):
            restored[t][y]+=mass*sigma[t]*pt[t][y]
        for x in idx:
            a=expectation(sigma,lambda t:Q(pt[t],x+t))
            mean=expectation(sigma,lambda t:Q(P,x+t))
            retained+=mass*X[x]*mean**2
            ea2+=mass*X[x]*a**2
            for t in idx:
                f=Q(P,x+t)
                g=Q(pt[t],x+t)
                w=mass*X[x]*sigma[t]
                ex2+=w*f*f
                ey2+=w*g*g
                exy+=w*f*g
                eya+=w*g*a
                predloss+=w*(f-a)**2
                var+=w*(f-mean)**2
    assert restored==base and exy==ex2==meanB and eya==ea2
    assert var+retained==meanB and var<=predloss
    assert predloss<=2*(ey2-meanB)+2*(ey2-ea2)
    z=max(R(0),(ey2-meanB)/(14*meanB),(meanB-ea2)/(4*meanB))
    assert predloss<=64*z*meanB
    counts['mixture_variances']+=1
    return counts

def parameters():
    assert ln(R(8))[0]>R(201,100)
    assert ln(R(10,3))[0]>1
    counts=Counter()
    # Rational square roots of eta.
    for u,s in product((R(1),R(15,4),R(2**40),R(10**100)),
                       (R(1,10**5),R(1,10**12),R(1,10**80))):
        eta=s*s; w=u/eta; d=w**-4
        l,r=ln(w)
        for z in (eta,s,(eta+s)/2):
            W=u/z
            H=10**8*((u+r)/z+u*r)
            n=10**5*W*r+1
            assert H<=w**3 and 4*n<=w*w
            assert H>=10**8*max(W,u,r)
            assert 10*n*H*u+2<=H**4
            assert (1+18*r)/H<=R(1,1000)*z
            assert (4+1600*u)*d+808*u/H+4*u/w**3<=z
            assert 20*z*H*(2*n+1)+210*H*u*(1+2*r)<=5*10**6*H*u*l
            assert R(2,1000)/l<1
            assert 10*H*u/w**4 * 2*W/H+12*u/w**6<=z
            assert (d+12*z)*(1+14*z)<=14*z
            assert 65*z*R(1,100)/z+R(6,100)<1
            if z==s:
                assert H<=10**8*(4*w+u*ln(u)[1])
            j=H//(100*u); h=j//100
            if not h%2:h-=1
            assert j>=400 and 100*h<=j<=200*h and h>=H/(40000*u)
            assert R(j,h)*(d+(j-1)*u/H)<=R(201,100)
            for theta in (w**-6/4,w**-100):
                rad=theta**2*w**-12
                assert 24*rad**2/theta<=w**-16
                assert 2*rad**2+2*w**6*rad**2<=w**-16
                assert (20*u/d+1)*theta<R(1,2)
                assert 1/(1/theta+2*n)>=theta/2
                assert 1/(2/theta+6)>=theta/3
                counts['parameter_choices']+=1
    # The maximum-ratio calculation, including the point v=j/(j-h).
    for j in range(400,1001,13):
        h=(j//100-1)//2*2+1
        for v in (R(0),R(19,20),R(1),R(j,j-h),R(17,16),R(100)):
            assert max(v-1,0)**h<=R(h,j)**h*v**j
            counts['positive_tail_cases']+=1
    return counts

def main():
    counts=parameters()
    for n,seed in product(range(3,8),range(1,7)):
        counts+=finite_cases(n,seed)
    print(json.dumps(dict(status='passed',**counts),indent=2))

if __name__=='__main__':
    main()

