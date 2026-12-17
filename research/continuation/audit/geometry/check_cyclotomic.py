"""Exact arithmetic checks for cyclotomic_filters.tex.

Works over Z, Q and small finite fields, with no numerical root approximations.
The asymptotic estimates and projection volume proof are written arguments.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product, combinations
from math import comb, gcd, isqrt, prod
from random import Random
import json

stat = Counter()
rng = Random(142_151_221)

def primes(n):
    return [p for p in range(2,n+1) if all(p%j for j in range(2,isqrt(p)+1))]

@lru_cache(None)
def divs(n):
    return [d for d in range(1,n+1) if n%d == 0]

@lru_cache(None)
def phi(n):
    return sum(gcd(i,n)==1 for i in range(1,n+1))

@lru_cache(None)
def factors(n):
    return [p for p in divs(n) if len(divs(p)) == 2]

def Lambda_exp(n):
    f=factors(n)
    return f[0] if len(f)==1 else 1

@lru_cache(None)
def mobius(n):
    return 0 if any(n%(p*p)==0 for p in factors(n)) else (-1)**len(factors(n))

@lru_cache(None)
def ramanujan(n,j):
    return sum(d*mobius(n//d) for d in divs(gcd(n,j)))

def mul(p,q):
    v=[0]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):
            v[i+j]+=a*b
    return tuple(v)

def divide(p,q):
    assert q[-1]==1
    a=list(p)
    b=[0]*(len(p)-len(q)+1)
    for j in reversed(range(len(b))):
        b[j]=a[j+len(q)-1]
        for h,c in enumerate(q):
            a[j+h]-=c*b[j]
    assert not any(a)
    return tuple(b)

@lru_cache(None)
def cycl(n):
    a=(-1,)+ (0,)*(n-1) + (1,)
    for d in divs(n)[:-1]:
        a=divide(a,cycl(d))
    assert len(a)==phi(n)+1 and a[-1]==1
    return tuple(a)

def evalpoly(P,a):
    v=0
    for b in reversed(P):
        v=v*a+b
    return v

def deriv(P):
    return tuple((j+1)*a for j,a in enumerate(P[1:]))

def remcols(k,P):
    m=len(P)-1
    a=(1,)+(0,)*(m-1)
    for t in range(k):
        yield a
        a=tuple(x-a[-1]*y for x,y in zip((0,)+a,P[:-1]))

def det(A):
    A=list(map(list,A))
    m=len(A)
    r=1
    s=1
    for j in range(m):
        u=next((i for i in range(j,m) if A[i][j]), None)
        if u is None: return 0
        if u!=j:
            A[j], A[u] = A[u], A[j]
            s=-s
        x=A[j][j]
        for i in range(j+1,m):
            for h in range(j+1,m):
                z=A[i][h]*x - A[i][j]*A[j][h]
                assert z%r==0
                A[i][h]=z//r
        r=x
    return s*r

def resultant(P,Q):
    m=len(P)-1
    # Norm of Q in Z[X]/P via the integer multiplication matrix.
    cols=list(remcols(m+len(Q)-1,P))
    A=[[sum(c*cols[i+j][h] for j,c in enumerate(Q)) for i in range(m)]
          for h in range(m)]
    return abs(det(A))

def check_resultants():
    for n in range(1,36):
        P=cycl(n)
        if n>1:
            assert abs(evalpoly(P,1))==Lambda_exp(n)
        test=resultant(P,deriv(P))
        rhs=prod(p**(phi(n)//(p-1)) for p in factors(n))
        assert rhs*test==n**phi(n)
        stat["discriminants"]+=1
        for d in range(1,n):
            expected=Lambda_exp(n//d)**phi(d) if n%d==0 else 1
            assert resultant(P,cycl(d))==expected
            stat["resultants"]+=1
        if n==1: continue
        for d in divs(n)[:-1]:
            left=prod(Lambda_exp(n//e)**phi(e) for e in divs(d))
            assert left==Lambda_exp(n//d)**(phi(n)//phi(n//d))
            stat["divisor identities"]+=1

def determinant_case(k,u):
    r=len(u)-1
    P=(1,)
    for n in range(1,r+1):
        for _ in range(u[n]): P=mul(P,cycl(n))
    m=len(P)-1
    assert k>=m>=1 and u[1]>=1
    A=list(remcols(k,P))
    gram=[[sum(a[i]*a[j] for a in A) for j in range(m)] for i in range(m)]
    remdet=det(gram)
    assert remdet>0
    stat["remainder determinants"]+=1
    # Exact Hermitian scalar products of the first m columns of V,
    # after summation over all primitive roots in each order.
    def g(i,j):
        return sum(ramanujan(n,i-j)*sum(comb(i,h)*comb(j,h) for h in range(u[n]))
                   for n in range(1,r+1))
    V=[[g(i,j) for j in range(m)] for i in range(m)]
    hermite=det(V)
    rhs=1
    hadamard=1
    for n in range(1,r+1):
        if u[n]==0: continue
        rhs*=(n**phi(n)//prod(p**(phi(n)//(p-1)) for p in factors(n)))**(u[n]**2)
        for d in divs(n)[:-1]:
            rhs*=Lambda_exp(n//d)**(2*phi(d)*u[n]*u[d])
        for h in range(u[n]):
            norm_sq=sum(comb(t,h)**2 for t in range(k))
            assert norm_sq<=k*comb(k,h)**2
            hadamard*=norm_sq**phi(n)
    assert hermite==rhs
    assert remdet*hermite<=hadamard
    stat["Hermite determinants and Hadamard tests"]+=1
    for n in range(1,r+1):
        if u[n]==0: continue
        p=next(p for p in primes(250) if (p-1)%n==0)
        roots=[x for x in range(1,p) if evalpoly(cycl(n),x)%p==0]
        assert len(roots)==phi(n)
        for h in range(u[n]):
            for a in roots:
                W=[comb(t,h)*pow(a,t-h,p)%p for t in range(k)]
                for t in range(m,k):
                    assert (W[t]-sum(x*y for x,y in zip(W,A[t])))%p==0
                    stat["finite field Hasse evaluations"]+=1
    for i in range(m,k):
        j=rng.randrange(k)
        assert g(i,j)==sum(A[i][h]*V[h][l]*A[j][l]
            for h in range(m) for l in range(m))
        stat["complex Gram entries"]+=1
    return A,remdet

def check_matrices():
    for r in range(1,16):
        for m in range(max(1,r//2),16):
            u=[0,m]+[rng.randrange(1+m//n) for n in range(2,r+1)]
            M=sum(phi(n)*u[n] for n in range(1,r+1))
            if M<=31: determinant_case(M+rng.randrange(3,28),u)

def check_log_squares():
    for r in range(1,81):
        # Independent log p coefficients of the edge decomposition.
        y=[Q(rng.randrange(20),20) for _ in range(r+1)]
        w=[Q(0)]+[Q(phi(n),n*n) for n in range(1,r+1)]
        for p in primes(r):
            val=0
            squares=0
            up=[Q(0)]*(r+1)
            down=[Q(0)]*(r+1)
            for n in range(1,r+1):
                t=p
                while n*t<=r:
                    a=w[n]/t
                    val-=2*a*y[n]*y[n*t]
                    squares+=a*(y[n]-y[n*t])**2
                    up[n]+=a/w[n]
                    down[n*t]+=a/w[n*t]
                    assert 1<=a/w[n*t]<=2
                    t*=p
            assert val==squares-sum((up[n]+down[n])*w[n]*y[n]**2
                for n in range(1,r+1))
            stat["prime coefficients of square completion"]+=1
            for n in range(1,r+1):
                j=sum(Lambda_exp(t)==p for t in divs(n))
                assert j<=down[n]<=2*j
                q=r//n
                fac=sum(q//t for t in range(1,q+1) if Lambda_exp(t)==p)
                assert fac<=q*up[n]<=2*fac
                stat["diagonal coefficients"]+=1

def check_cubes():
    for k,B,u in [(11,1,[0,2]), (13,1,[0,3]), (14,1,[0,2,1]),
                  (15,1,[0,3,1]),(16,1,[0,3,1,1]),(10,2,[0,2,1])]:
        A,d=determinant_case(k,u)
        m=len(A[0])
        fibers={}
        for c in product(range(B+1),repeat=k):
            a=tuple(sum(x*y for x,y in zip(row,c)) for row in zip(*A))
            fibers.setdefault(a,[]).append(c)
        # Cauchy--Binet for all minors, with a direct count of the image.
        minors=[abs(det([A[i] for i in rows])) for rows in combinations(range(k),m)]
        assert len(minors)==comb(k,m)
        assert sum(a*a for a in minors)==d
        assert len(fibers) <= (B+1)**m*sum(minors)
        assert sum(minors)**2<=comb(k,m)*d
        stat["integer maximal minors"]+=len(minors)
        stat["zonotope image bounds"]+=1
        n=(B+1)**k
        assert sum(map(len,fibers.values()))==n
        # H = log n - (1/n) log(prod s^s). The bound below uses pi e/6 < 3/2.
        mass=prod(len(v)**len(v) for v in fibers.values())
        assert n**(2*n)*2**(m*n)<=(3**m*(B+1)**(2*m)*d)**n*mass**2
        stat["exact entropy tests"]+=1
        for vs in fibers.values():
            if len(vs)<=1: continue
            for q in vs[1:]:
                a=[x-y for x,y in zip(q,vs[0])]
                assert max(map(abs,a))<=B
                assert any(a)
                assert all(sum(c*comb(i,j) for i,c in enumerate(a))==0
                           for j in range(u[1]))
                stat["moment collisions"]+=1

if __name__=="__main__":
    check_resultants()
    check_log_squares()
    check_matrices()
    check_cubes()
    print(json.dumps(dict(stat),sort_keys=True,indent=2))
