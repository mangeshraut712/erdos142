"""Exact checks of dual_powers.tex. All entropy tests use integer powers."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod, isqrt
import json


def shifted_conv(a,b,sign=1,xor=False):
    p=len(a)
    c=[0]*p
    for i,u in enumerate(a):
        if not u:continue
        for j,v in enumerate(b):
            c[(i^j) if xor else (i+sign*j)%p]+=u*v
    return tuple(c)


def conv_powers(a,t,xor=False):
    z=[(1,)+(0,)*(len(a)-1)]
    for _ in range(t):z.append(shifted_conv(z[-1],a,xor=xor))
    return z


def entropy(c):
    # exp(T H), T = sum c
    T=sum(c)
    return F(T**T,prod(x**x for x in c))


def affinity(X,UV,w,out):
    p=len(X)
    # All positions are already mixed, U = V + X.
    T=sum(X)
    U=[sum(UV[i]) for i in range(p)]
    V=[sum(row[j] for row in UV) for j in range(p)]
    assert T==sum(U)==sum(V)
    IU=entropy(X)*entropy(U)/entropy([c for row in UV for c in row])
    IV=entropy(X)*entropy(V)/entropy([c for row in UV for c in row])
    y=sum(w)
    prec=1<<96
    log_lower=F(1)
    for x in range(p):
        if not X[x]:continue
        c=[UV[(v+x)%p][v] for v in range(p)]
        nums=[w[(v+x)%p]*w[v] for v in range(p)]
        lo=sum(isqrt(z*prec*prec) for z in nums)
        lower=F(lo,prec*y)**(2*X[x])
        geometric=prod(F(z*X[x]*X[x],k*k*y*y)**k
                       for z,k in zip(nums,c) if k)
        if lower<geometric:
            assert all(bool(z)==bool(k) for z,k in zip(nums,c))
            distinct={F(z,k*k) for z,k in zip(nums,c) if k}
            assert len(distinct)==1
            assert (distinct.pop()*F(X[x],y)**2)**X[x]==geometric
            lower=geometric
            out["exact_affinity_equalities"]+=1
        assert lower>=geometric
        out["affinities"]+=1
        log_lower*=lower
    assert log_lower*IU*IV*F(y,T)**(2*T)>=1
    out["affinity_averages"]+=1
    return IU,IV


def conditional(a,t,u,out):
    p=len(a);m=sum(a)
    power=conv_powers(a,t)
    N=power[t][u]
    if N==0:return
    R=F(m**t,N)**N
    q=t//3
    X=[a[x]*power[t-1][(u-x)%p] for x in range(p)]
    assert sum(X)==N and entropy(X)**t*R>=m**(N*t)
    D=F(entropy(X)**t,N**N)
    assert 1<=D<=R
    w=[sum(power[i][x]*power[t-i][(u-x)%p] for i in range(q-1,2*q+1))
       for x in range(p)]
    assert sum(w)==N*(q+2)
    UV=[[0]*p for _ in range(p)]
    for i in range(q,2*q+1):
        U=[0]*p;V=[0]*p;UV_i=[0]*(p*p)
        for x in range(p):
            if not a[x]:continue
            for v in range(p):
                y=(x+v)%p
                d=power[i-1][v]*power[t-i][(u-y)%p]
                U[y]+=d;V[v]+=d;UV[y][v]+=d;UV_i[y*p+v]+=d
        assert sum(U)==N and sum(V)==N
        J=entropy(UV_i)
        assert (entropy(U)*entropy(X)/J)**i<=D
        assert (entropy(V)*entropy(X)/J)**(t-i+1)<=D
        out["reverse_chain_bounds"]+=2
    assert all(sum(UV[i])<=w[i] and sum(row[i] for row in UV)<=w[i]
               for i in range(p))
    assert sum(z>0 for z in w)<=(t+1)*m**t
    IU,IV=affinity([(q+1)*z for z in X],UV,w,out)
    assert max(IU,IV)**q<=D**(q+1)
    out["conditioned_sums"]+=1


def decomposed(a,out):
    p=len(a);D=sum(a);m=D//max(a)
    b=[x*m for x in a];r=D
    terms=[]
    while r:
        assert all(0<=z<=r for z in b) and sum(b)==r*m
        ids=sorted(range(p),key=lambda i:-b[i])[:m]
        mask=[int(i in ids) for i in range(p)]
        ell=min(b[i] if mask[i] else r-b[i] for i in range(p))
        assert ell>0
        terms.append((ell,mask))
        b=[z-ell*f for z,f in zip(b,mask)]
        r-=ell
    assert sum(w for w,_ in terms)==D
    assert len(terms)<=p
    assert all(sum(w*g[i] for w,g in terms)==a[i]*m for i in range(p))
    out["nonuniform_decompositions"]+=1
    for t in [2,3]:
        lhs=sum(x*x for x in conv_powers(a,t)[t])
        rhs=sum(w*sum(x*x for x in conv_powers(g,t)[t]) for w,g in terms)
        assert F(lhs,D**(2*t))<=F(rhs,D*m**(2*t))
        out["convex_moments"]+=1


def walsh(a):
    return tuple(sum((-1)**((i&j).bit_count())*x for i,x in enumerate(a))
                 for j in range(len(a)))


def walsh_filter(mu,w,out):
    p=len(mu);L=sum(x*x for x in w);D=sum(mu)
    rho=tuple(x*x for x in walsh(w))
    assert sum(rho)==p*L
    assert walsh(rho)==tuple(p*x for x in shifted_conv(w,w,xor=True))
    nu=shifted_conv(mu,rho,xor=True)
    assert walsh(nu)==tuple(x*y for x,y in zip(walsh(mu),walsh(rho)))
    assert all(abs(x)<=abs(y)*p*L for x,y in zip(walsh(nu),walsh(mu)))
    assert p*sum(x*x for x in nu)<=sum(x>0 for x in w)*sum(nu)**2
    assert sum(nu)==D*p*L
    out["filtered_laws"]+=1


def signs(a,out):
    for t in range(1,5):
        power=conv_powers(a,2*t)
        mid=sum(x*x for x in power[t])
        assert mid<=max(power[t])*sum(a)**t
        for r in range(2*t+1):
            assert max(shifted_conv(power[r],power[2*t-r],-1))<=mid
            out["signed_equations"]+=1


def main():
    out=Counter()
    for p in [3,4,5,7]:
        for s in range(1,1<<p):
            a=[(s>>i)&1 for i in range(p)]
            signs(a,out)
            if sum(a)>3 or (p>5 and s%5):continue
            for t in range(3,9):
                if sum(a)**t>900:continue
                for u in range(p):conditional(a,t,u,out)
    vectors=[a for a in product(range(3),repeat=4) if any(a)]
    for mu in vectors:
        for w in vectors:walsh_filter(mu,w,out)
    for a in product(range(4),repeat=5):
        if any(a):decomposed(a,out)
    print(json.dumps(dict(out),sort_keys=True,indent=2))


if __name__=='__main__':
    main()

