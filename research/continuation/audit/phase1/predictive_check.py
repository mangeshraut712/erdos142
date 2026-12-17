#!/usr/bin/env python3
"""Finite checks for the written audit of PREDICTIVE_LAWS.tex.
Only arithmetic over exact integers, symbolic logs of primes and rational intervals.
"""
from fractions import Fraction as R
from collections import Counter
from functools import lru_cache
from itertools import product
from math import prod
import json
from threshold_check import ln

def normalize(a):
    a = list(map(R,a))
    c = sum(a)
    return [x/c for x in a]

def expectation(p,f):
    return sum(q*f(i) for i,q in enumerate(p))

def square_mean(Q,p):
    return expectation(p,lambda i: Q[i]**2)

@lru_cache(None)
def factor(n):
    # Used only on small integers from history probabilities.
    assert isinstance(n,int) and 0<n<10**13
    a = Counter()
    j=2
    while j*j<=n:
        while n%j==0:
            n//=j
            a[j]+=1
        j+=1
    if n!=1:
        a[n]+=1
    return dict(a)

def addlog(v,r,t):
    assert r>0
    for sign,n in ((1,r.numerator),(-1,r.denominator)):
        for prime,pow_ in factor(n).items():
            v[prime]+=sign*pow_*t

def kladd(v,p,q,c):
    assert sum(p)==sum(q)==1
    for a,b in zip(p,q):
        if a:
            addlog(v,a/b,c*a)

def combination(*pairs):
    ans=Counter()
    for c,a in pairs:
        for p,v in a.items():
            ans[p]+=c*v
    return {p:x for p,x in ans.items() if x}

def histories(N,init,P,mu):
    idx=range(N)
    def predict(p,seq,nxt=0):
        v=[init[t]*prod(p[(o-t)%N] for o in seq) for t in idx]
        z=sum(v)
        if not z:
            return z,None,None
        tau=normalize(v)
        def one(seq):
            return expectation(tau,lambda t:prod(p[(o-t)%N] for o in seq))
        nu=[one([x]) for x in idx]
        pair=[one(x) for x in product(idx,repeat=2)]
        return z,tau,(nu,pair)
    D=Counter()
    kladd(D,P,mu,R(1))
    K=[]; e=[]; J=[]
    trials=0
    for i in range(6):
        M=Counter(); T=Counter(); A=Counter()
        weights=[]
        for seq in product(idx,repeat=i):
            mass,tau,pred=predict(P,seq)
            if not mass:continue
            mass0,tau0,pred0=predict(mu,seq)
            assert mass0
            weights.append(mass)
            nu,pi=pred
            lam,gamma=pred0
            kladd(M,nu,lam,mass)
            kladd(A,pi,gamma,mass)
            kladd(T,tau,tau0,mass)
            trials+=1
        assert sum(weights)==1
        e.append(combination((1,D),(-1,M)))
        K.append(combination((1,T)))
        J.append(combination((1,A),(-2,M)))
    assert not K[0]
    for i in range(5):
        assert not combination((1,K[i+1]),(-1,K[i]),(-1,e[i]))
        assert not combination((1,e[i]),(-1,e[i+1]),(-1,J[i]))
    for n in (1,2):
        assert not combination(*[(2*n-i,J[i]) for i in range(n,2*n)],
            (-n,e[n]),(-1,K[n+1]),(1,K[2*n+1]))
    return trials

def posterior(N,m,seed):
    idx=range(N)
    xi=normalize([2+(i+seed)%3 for i in idx])
    X=normalize([2+(i*seed)%5 for i in idx])
    F=[R(2+((seed+3)*i+1)%6,4) for i in idx]
    assert min(F)>=R(1,2) and max(F)<=2
    def kernel(i,j):
        return expectation(X,lambda x:F[(x+i)%N]*F[(x+j)%N])
    Z=[[kernel(i,j) for j in idx] for i in idx]
    raw=[xi[i]*xi[j]*Z[i][j]**m for i,j in product(idx,repeat=2)]
    c=sum(raw)
    J=normalize(raw)
    nu=[sum(J[i*N:(i+1)*N]) for i in idx]
    assert all(sum(J[k*N+i] for k in idx)==nu[i] for i in idx)
    assert all(R(1,2**(4*m))<=xi[i]/nu[i]<=2**(4*m) for i in idx)
    # Deconvolve nu against a nontrivial shift of small weight.
    tau=[R(999,1000),R(1,1000)]+[R(0)]*(N-2)
    z=-tau[1]/tau[0]
    P=[sum(z**j*nu[(i-j)%N] for j in idx)/(tau[0]*(1-z**N)) for i in idx]
    assert min(P)>0 and sum(P)==1
    assert all(sum(tau[t]*P[(i-t)%N] for t in idx)==nu[i] for i in idx)
    def q(p,x):
        return expectation(p,lambda y:F[(x+y)%N])
    def B(p,t):
        return expectation(X,lambda x:q(p,x+t)**2)
    # One-X tilt identity for each physical shift.
    for t in idx:
        left=sum(P[i]*P[j]*Z[(t+i)%N][(t+j)%N]**2 for i,j in product(idx,repeat=2))
        right=R(0)
        for x in idx:
            pt=normalize([P[i]*F[(x+t+i)%N] for i in idx])
            right+=X[x]*q(P,x+t)**2*B(pt,t)
        assert left==right
    first=[R(0)]*N
    second=[R(0)]*(N*N)
    original=[R(0)]*(N*N)
    normdiff=biasednorm=R(0)
    joint=[]
    for draw in product(idx,repeat=m):
        h=[prod(F[(x+i)%N] for x in draw) for i in idx]
        W=[xi[i]*h[i] for i in idx]
        A=normalize(W)
        mass=prod(X[x] for x in draw)*sum(W)**2/c
        joint.append(mass)
        for i in idx:
            assert R(1,2**(6*m))<=A[i]/nu[i]<=2**(6*m)
            first[i]+=mass*A[i]
            for j in idx:
                second[i*N+j]+=mass*A[i]*A[j]
        # Tilt the product of the old posterior and the original label.
        tilt=[[P[y]*A[(t+y)%N]/nu[(t+y)%N] for y in idx] for t in idx]
        sigma=[tau[t]*sum(tilt[t]) for t in idx]
        pt=[normalize(row) for row in tilt]
        assert sum(sigma)==1
        for t in idx:
            assert sigma[t]<=2**(6*m)*tau[t]
            for y in idx:
                assert pt[t][y]<=2**(12*m)*P[y]
                original[t*N+y]+=mass*sigma[t]*pt[t][y]
            biasednorm+=mass*sigma[t]*B(pt[t],t)
            normdiff+=mass*sigma[t]*expectation(X,lambda x:(q(pt[t],x+t)-q(P,x+t))**2)
        for x in idx:
            assert q(A,x)==expectation(sigma,lambda t:q(pt[t],x+t))
    assert sum(joint)==1 and first==nu and second==J
    assert original==[tau[i]*P[j] for i,j in product(idx,repeat=2)]
    assert normdiff==biasednorm-expectation(tau,lambda t:B(P,t))
    return len(joint)

def square_completion():
    trials=0
    for s,t,j,a,c,x,y,d in product(
           (R(1,3),R(1),R(2)),(R(1,8),R(1,4),R(1,10**60)),
           (1,2),(-1,0,R(3,2)),(R(1,7),0),(-2,1,5),(0,1),(0,R(1,2))):
        tau=1/(1/t+j/s)
        values=[x-c,y-c][:j]
        center=tau*(a/t+sum(values)/s)
        left=(d-a)**2/t+sum((v-d)**2 for v in values)/s
        right=(d-center)**2/tau+sum((v-a)**2 for v in values)/s-tau*(sum(v-a for v in values)/s)**2
        assert left==right
        v=s+t; z=a+c
        for q in (R(1),R(9,2),R(4*10**60)):
            assert -(x-z)**2/(2*v)-q*(x-z)*d/v==-(x-z+q*d)**2/(2*v)+q*q*d*d/(2*v)
        trials+=1
    return trials

def constants():
    # The earlier variance claim fails for H=w^6.
    w=10**10; u=R(1); H=R(w**6)
    assert R(1,w**4)+2*u/H>4*u/H
    # Corrected estimate, recurrence, entropy and rounded lattice.
    total=0
    for u,eta in product((R(1),R(20),R(10**4),R(10**20)),(R(1,10**10),R(1,10**24))):
        w=u/eta; loglo,loghi=ln(w)
        n_hi=10**5*w*loghi+1
        assert 4*n_hi<=w*w
        for H in (w**2,w**6,100*(u**2+loghi)/eta):
            delta=w**-4
            assert delta+2*u/H<=R(1,2)
            assert 40*u*delta+80*u*u/H<=eta
            assert 10*H*u*n_hi+2<=H**4
            assert 1+ln(1+2*H**4)[1]<=6*ln(H)[0]
            assert delta+(1+6*ln(H)[1])/H+12*u*w**-6<=3*eta
            assert 20*eta*H*(2*n_hi+1)+210*H*u*(1+2*loghi)<=5*10**6*H*u*loglo
            assert 20*eta*H*n_hi+210*H*u+5*10**6*H*u*loghi<=10**7*H*u*loglo
            assert (10**5*w*loglo)**2 * eta**2*H/(2*u) >= 10**7*H*u*loghi
            assert R(1,96)-R(3,10)/256>R(1,200)
            assert delta+12*eta < R(14)*eta/(1+14*eta)
            for radius,eps in ((w**-12,w**-16),(w**-7/100,w**-8/10),(w**-5/100,w**-4/20)):
                assert 40*radius**2*w**6<=eps
                assert 2*eps+2*eps/H<=delta/2
                assert 8*eps<=H*u/(4*w**2)
                assert 2*(2*n_hi)*5*H*u*w**-6+8*eps<=R(3,10)*H*u/w**2
                assert 2*eps+2*radius**2+2*radius**2*w**6<=3*eps
                total+=1
    return total

def arithmetic():
    A=1+R(1,10**7)
    assert 3*(A-1+R(1,10**8)*A)<R(1,10**6)
    assert (R(1,10**6)+A-1)/(A-R(999,1000))<R(2,1000)
    assert 1-R(1,10**6)-R(4,1000)*A>R(99,100)
    assert R(1,2**40)+R(2,2**20)*A+R(1,2**40)<R(1,1000)
    assert R(998,1000)**17*R(128,10)>R(11,10)**17
    assert ln(R(99,80))[0]*100>10-ln(R(99,100))[0]
    # Improved self-kernel bound.
    assert R(19,10)*ln(R(1988,1110))[0]>1-ln(R(99,200))[0]/10
    assert R(2,2**10)<R(1,100)
    assert ln(R(11,10))[0]-R(450,10**20)-R(1,10**40)>ln(R(109,100))[1]
    assert R(109,100)*(1-R(101,10**5))>=R(108,100)
    assert (R(103,100)+R(1,2**20))**2<R(108,100)
    return 12

def main():
    histories_count=0
    for n in (3,4):
        for seed in range(3):
            init=normalize([1+(2*i+seed)%3 for i in range(n)])
            p=normalize([(3*i+seed+1)%4 for i in range(n)])
            mu=normalize([2+(i*seed+1)%3 for i in range(n)])
            histories_count+=histories(n,init,p,mu)
    post=0
    for n,m,seed in product((3,4,5),(1,2,3),(1,2,3)):
        post+=posterior(n,m,seed)
    print(json.dumps(dict(status='passed',history_laws=histories_count,
       tilted_posteriors=post,square_completions=square_completion(),
       parameter_combinations=constants(),arithmetic_bounds=arithmetic()),indent=2))

if __name__=='__main__':
    main()

