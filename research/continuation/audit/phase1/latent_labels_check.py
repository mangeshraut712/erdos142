#!/usr/bin/env python3
"""Finite checks for LATENT_LABELS.tex using exact rationals and symbolic logs."""
from fractions import Fraction as R
from itertools import product
from math import prod
from collections import Counter
from predictive_check import normalize,expectation,kladd,combination
from threshold_check import ln
import json

def tagged_histories(n,a,seed,length=3):
    tag=range(a);sites=range(n);labels=list(product(tag,sites))
    prior=normalize(1+(i+seed)%3 for i in sites)
    p=normalize(1+(i+seed*b+2*b*i)%5 for b,i in labels)
    q=normalize(1+(3*i+2+b+seed)%4 for b,i in labels)
    def value(l,b,i):return l[n*b+i%n]
    def posterior(l,hist):
        z=[prior[t]*prod(value(l,b,i-t) for b,i in hist) for t in sites]
        tau=normalize(z)
        def predictive(word):
            return expectation(tau,lambda t:prod(value(l,b,i-t) for b,i in word))
        m=[predictive([h]) for h in labels]
        pair=[predictive(word) for word in product(labels,repeat=2)]
        return sum(z),tau,m,pair
    D=Counter()
    kladd(D,p,q,R(1))
    K=[]; e=[]; J=[]
    counts=Counter()
    for k in range(length+1):
        U=Counter();V=Counter();W=Counter();mass=R(0)
        for hist in product(labels,repeat=k):
            z,tau,m,pi=posterior(p,hist)
            _,tau0,m0,gamma=posterior(q,hist)
            mass+=z
            kladd(U,tau,tau0,z)
            kladd(V,m,m0,z)
            kladd(W,pi,gamma,z)
            for b in tag:
                assert sum(value(m0,b,i) for i in sites)==sum(value(q,b,i) for i in sites)
            counts['tagged_histories']+=1
            # Test the conditional mixture formula before applying hypercontractivity.
            h=[R(1+(seed+2*i+b)%7,5) for b,i in labels]
            pair=R(0)
            for j,x in enumerate(h):
                for l,y in enumerate(h):pair+=x*y*gamma[j*len(labels)+l]
            means=[[sum(value(q,b,i)*value(h,b,i+t) for i in sites)
                    for t in sites] for b in tag]
            direct=expectation(tau0,lambda t:sum(B[t] for B in means)**2)
            assert direct==pair
            for X,Y in product(means,repeat=2):
                assert expectation(tau0,lambda t:X[t]*Y[t])**2<=(
                    expectation(tau0,lambda t:X[t]**2)*expectation(tau0,lambda t:Y[t]**2))
                counts['pair_mixture_bounds']+=1
        assert mass==1
        K.append(U);e.append(combination((1,D),(-1,V)))
        J.append(combination((1,W),(-2,V)))
    assert not combination((1,K[0]))
    for j in range(length):
        assert not combination((1,K[j+1]),(-1,K[j]),(-1,e[j]))
        assert not combination((1,e[j]),(-1,e[j+1]),(-1,J[j]))
        counts['chain_rules']+=1
    return counts

def completion():
    counts=Counter()
    for tag,seed,n,t in product(range(1,5),range(1,5),range(7),
                              (R(1,1000),R(1,10**30),R(1,10**200))):
        variance=[R(1,2)+R((seed*i+tag)%7,7) for i in range(n)]
        center=[R((i+seed+7*tag)%11-5,3) for i in range(n)]
        obs=[R((i*i+seed*(i+tag))%13-6,4) for i in range(n)]
        v=1/(1/t+sum(1/s for s in variance))
        z=v*sum((x-c)/s for x,c,s in zip(obs,center,variance))
        assert t/2<=v<=t
        def energy(y):
            return y*y/t+sum((x-y-c)**2/s for x,c,s in zip(obs,center,variance))
        for y in (R(0),R(1,17),R(-11,4),R(10**40)):
            assert energy(y)-energy(z)==(y-z)**2/v
            counts['precision_identities']+=1
    return counts

def clipping():
    counts=Counter()
    for n,m,z,k in product(range(2,10),range(2,9),range(1,5),(1,3,15,100)):
        rho=normalize(1+(i*z)%7 for i in range(n))
        p=normalize(1+(i*i+z)%11 for i in range(m))
        floor=R(1,10**5)
        A=[[R(((1+i)*j+z*i+7*j)%31,2) for j in range(m)] for i in range(n)]
        A[-1][-1]=R(10**z)
        x=[floor+expectation(p,lambda j:A[i][j]) for i in range(n)]
        y=[floor+expectation(p,lambda j:min(A[i][j],k)) for i in range(n)]
        b=expectation(rho,lambda i:x[i]**2)
        c=expectation(rho,lambda i:y[i]**2)
        drop=expectation(rho,lambda i:(x[i]-y[i])**2)
        tail=expectation(rho,lambda i:expectation(p,
             lambda j:A[i][j]**2 if A[i][j]>k else R(0)))
        assert b>=c and tail>=drop>=0
        assert max(R(0),b+c-drop)**2<=4*b*c
        if b>c:
            lo,hi=ln(b/c)
            a=min(R(1),lo)
            assert tail>=a*a*b/16
            counts['positive_clipping_drops']+=1
        counts['clipping_laws']+=1
    return counts

def lift():
    count=0
    for n,m,seed in product((2,3,8),(2,3,4),range(1,13)):
        mu=normalize(1+(i*i+3*seed)%11 for i in range(n*m))
        proj=[(5*i+seed)%n for i in range(n*m)]
        base=[sum(t for t,j in zip(mu,proj) if j==k) for k in range(n)]
        post=normalize(1+(k*seed+5*k*k)%7 for k in range(n))
        w=[t*post[j]/base[j] for t,j in zip(mu,proj)]
        assert [sum(t for t,j in zip(w,proj) if j==k) for k in range(n)]==post
        assert max(t/u for t,u in zip(w,mu))==max(t/u for t,u in zip(post,base))
        count+=1
    return count

if __name__=='__main__':
    result=completion()+clipping()
    for n,a,seed,k in ((2,2,1,3),(2,2,3,3),(3,2,1,2),(2,3,2,2)):
        result.update(tagged_histories(n,a,seed,k))
    result['integer_likelihood_lifts']=lift()
    print(json.dumps(dict(status='passed',**result),indent=2))
