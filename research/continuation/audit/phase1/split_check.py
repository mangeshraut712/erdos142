#!/usr/bin/env python3
"""Finite chain-rule and Gram checks. Exact integers or rational log bounds."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product, combinations
from random import Random
from postenergy_check import entropy
from threshold_check import ln
from split_scalars import recurrence
import json

c=Counter()


@lru_cache(None)
def logbounds(x):
    return ln(x)


def reveals():
    _,_,rows=recurrence(13,42,0)
    rng=Random(18533)
    for p,m in product((3,4,7,17),range(2,9)):
        # Each row below is one joint atom, allowing repeated atoms.
        n=12
        X=[rng.randrange(p) for z in range(n)]
        W=[[rng.randrange(p) for _ in range(2*m)] for z in range(n)]
        # Keep hidden randomness in X after conditioning on the total.
        R=[(z%2,(sum(w)+(m-1)*x)%p) for z,(w,x) in enumerate(zip(W,X))]
        for z in range(n):
            target=z%3
            W[z][-1]=(W[z][-1]+target-R[z][1])%p
            R[z]=(R[z][0],target)
        assert all((sum(w)+(m-1)*x)%p==r[1] for r,w,x in zip(R,W,X))
        def e(values,side):
            return entropy(zip(side,values))/entropy(side)
        Q=[(x+w[0]+w[1])%p for x,w in zip(X,W)]
        RQ=list(zip(R,Q))
        d=e(X,R)
        u=e(Q,R)
        assert d<=u*e(X,RQ)
        assert d<=u*e((w[0] for w in W),R)*e((w[1] for w in W),R)
        costs=[]
        for j in range(m-1):
            val=F(1)
            for I in combinations(range(2*m),2*j+1):
                P=[(sum(w[i] for i in I)+j*x)%p for x,w in zip(X,W)]
                a=e(P,R)
                val=max(val,a)
                if j<=m-3 and min(I)>=2:
                    P2=[(x+y)%p for x,y in zip(P,Q)]
                    assert u*e(P,RQ)==e(zip(P,P2),R)<=a*e(P2,R)
                    c['erase_steps']+=1
                c['odd_subsets']+=1
            costs.append(val)
        assert logbounds(d)[1] <=sum(w*logbounds(y)[0] for w,y in zip(rows[m-2],costs))
        c['erase_bounds']+=1


def central():
    rng=Random(2013)
    for p in (3,5,8,11):
        n=15
        X=[i%p for i in range(n)]
        samples=[rng.randrange(p) for _ in range(n)]
        W=[[(((-1)**i)*v-(i%2)*x)%p for i in range(18)] for x,v in zip(X,samples)]
        d=entropy(X)
        h=entropy(zip(X,samples))/d
        for m in range(1,9):
            I=list(range(2*m+1))
            rng.shuffle(I)
            for flip in (False,True):
                x=[(-v if flip else v)%p for v in X]
                w=[[((u+v) if flip else u)%p for u in a] for a,v in zip(W,X)]
                def q(A):
                    return [(sum(a[i] for i in A)+((len(A)-1)//2)*v)%p for a,v in zip(w,x)]
                Y=q(I)
                U=[(y-v-a[I[0]])%p for y,v,a in zip(Y,x,w)]
                for j in range(m):
                    for _ in range(4):
                        S=rng.sample(I[1:],2*j+1)
                        B=q(S); C=q([k for k in I[1:] if k not in S])
                        assert all((b+c)%p==u for b,c,u in zip(B,C,U))
                        assert entropy(zip(Y,U,B))==entropy(zip(Y,B,C))
                        assert entropy(zip(Y,U,B))*entropy(Y)<=entropy(zip(Y,B))*entropy(zip(Y,C))
                        P=[(y-b)%p for y,b in zip(Y,B)]
                        assert entropy(zip(Y,B))==entropy(zip(B,P))<=entropy(B)*entropy(P)
                        assert entropy(zip(x,Y))<=d*h**len(I)
                        c['distinguished_cases']+=1
        def g(S,j):
            ys=[(sum(w[i] for i in S)+x*j)%p for x,w in zip(X,W)]
            return d*entropy(ys)/entropy(zip(X,ys))
        s=g({0},0)*g({0},1)
        for i in range(18):
            assert g({i},0)*g({i},1)==s
            c['equal_marginals']+=1
        for m in range(1,10):
            I=rng.sample(range(18),2*m)
            L=[sum(w[i] for i in I)%p for w in W]
            e=(d*h**len(I)/entropy(zip(X,L)))
            assert g(I,m)*d<=s*g(I[1:],m-1)*g(I[1:],m)*e**2
            c['even_steps']+=1


# Gaussian rational arithmetic over fourth roots of unity.
def plus(*args):
    return (sum(x for x,y in args),sum(y for x,y in args))


def mul(*args):
    a,b=F(1),F(0)
    for x,y in args:
        a,b=a*x-b*y,a*y+b*x
    return (a,b)


def sq(z):
    x,y=z
    return x*x+y*y


def conj(z):
    x,y=z
    return (x,-y)


def root(j):
    return ((1,0),(0,1),(-1,0),(0,-1))[j%4]


def gram():
    T=[0,1,3]
    lam=F(1,2); tau=lam**4/64
    # mu uniform on 0,1, all three phases have real mean >= 1/2.
    def u(t,x):
        return root(t*x)
    def kernel(t,r):
        return mul((F(1,2),0),plus(root(0),root(t-r)))
    def avg(p,x):
        return plus(*(mul((p[t],0),u(t,x)) for t in T))
    def energy(p):
        return sum(sq(avg(p,x)) for x in [0,1])/2
    for lead in T:
        p={t:F(1+(t==lead),4) for t in T}
        while 2*(1-p[lead])>tau:
            f={t:F(1 if t==lead else -1,2)/p[lead] for t in T}
            m=sum(p[t]*f[t] for t in T)
            laws=[{t:p[t]*(1+a*(f[t]-m)/4) for t in T} for a in [1,-1]]
            assert all(sum(r.values())==1 and all(0<r[t]<=3*p[t]/2 for t in T) for r in laws)
            assert 1-laws[0][lead]==(1-p[lead])*F(3,4)
            norm=sum(sq(plus(*(mul((p[t]*(f[t]-m),0),u(t,x)) for t in T))) for x in [0,1])/2
            assert sum(map(energy,laws))/2==energy(p)+norm/16
            c['gram_mean_steps']+=1
            p=laws[0]
        # The weighted mean distance from the barycenter is <=4*(1-p[lead]).
        for _ in range(4):
            if 4*(1-p[lead])<=tau: break
            p={t:1-F(3,4)*(1-v) if t==lead else F(3,4)*v for t,v in p.items()}
        assert 4*(1-p[lead])<=tau
        for x,y in product((0,1),repeat=2):
            G=plus(*(mul((p[t]*p[r],0),kernel(t,r),u(t,x),u(r,y)) for t,r in product(T,repeat=2)))
            target=mul((energy(p),0),avg(p,x),avg(p,y))
            assert sq(plus(G,mul((-1,0),target)))<=(2*tau+tau*tau)**2
            trunc=plus(*(mul((p[t]*p[r],0),kernel(t,r),u(t,x),u(r,y)) for t,r in product(T,repeat=2)
                          if sq(kernel(t,r))>=tau*tau))
            assert sq(trunc)>=(lam**4/8)**2
            c['restricted_correlations']+=1
    # A symmetric eligible max-entropy coupling. Each eligible output is uniform.
    A=((0,1,1),(1,1,0),(1,0,1))
    assert all(sum(v)==2 for v in A)
    q=Counter()
    for i,j in product(range(3),repeat=2):
        assert A[i][j]==A[j][i]
        d=(T[i]-T[j])%4
        if A[i][j]: assert sq(kernel(T[i],T[j]))>0
        q[d]+=F(A[i][j],6)
    assert [q[j] for j in range(4)]==[F(1,3),F(1,3),0,F(1,3)]
    cost=F(0)
    for t,r in product(T,repeat=2):
        if sq(kernel(t,r))<tau*tau:continue
        assert q[(t-r)%4]==F(1,3)
        cost+=F(1,9)/q[(t-r)%4]
        c['dual_entries']+=1
    assert cost<=3


if __name__=='__main__':
    reveals()
    central()
    gram()
    print(json.dumps(c,sort_keys=True,indent=2))

