"""Exact finite checks for the two prediction experiments.
Only integer products, rational linear algebra and formal log coefficients.
"""
import json
from itertools import product
from fractions import Fraction as Q
from math import prod
from collections import defaultdict, Counter
from functools import lru_cache

def law(v):
    total = sum(v)
    return [Q(x,total) for x in v]

@lru_cache(None)
def factors(n):
    assert n > 0
    out = []
    p = 2
    while p*p <= n:
        while n % p == 0:
            out.append(p)
            n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out

class Logs:
    def __init__(self):
        self.v = defaultdict(Q)

    def term(self, a, c):
        if not c:
            return
        assert a > 0
        for p in factors(a.numerator):
            self.v[p] += c
        for p in factors(a.denominator):
            self.v[p] -= c

    def kl(self, p, q, c):
        assert sum(p) == sum(q) == 1
        for x,y in zip(p,q):
            self.term(x/y,c*x)

    def check(self):
        assert not any(self.v.values())

counts = Counter()

def check_history(prior, p, g):
    """Direct calculation of the two Kullback chain identities.
    K_i+1-K_i = e_i and J_i = e_i-e_i+1."""
    n = len(p)
    prev = None
    for i in range(4):
        actual = []
        d_1 = Logs()
        d_2 = Logs() if prev is None else prev
        nxt = Logs()
        for obs in product(range(n),repeat=i):
            def state(v):
                a = [prior[t]*prod(v[(o-t)%n] for o in obs) for t in range(n)]
                w = sum(a)
                t = law(a)
                one = [sum(t[j]*v[(o-j)%n] for j in range(n)) for o in range(n)]
                two = [sum(t[j]*v[(o-j)%n]*v[(l-j)%n] for j in range(n))
                       for o,l in product(range(n),repeat=2)]
                return w,t,one,two
            a,t,o,pair = state(p)
            b,s,r,ref = state(g)
            actual.append(a)
            # Direct proof per history by resampling t after observation z.
            d_1.kl(t,s,-a)
            d_1.kl(o,r,a)
            d_1.kl(p,g,-a)
            for z in range(n):
                v = law([t[j]*p[(z-j)%n] for j in range(n)])
                w = law([s[j]*g[(z-j)%n] for j in range(n)])
                d_1.kl(v,w,a*o[z])
            if prev is not None:
                d_2.kl(o,r,-a)
            nxt.kl(pair,ref,a)
            nxt.kl(o,r,-a)
            counts['histories'] += 1
        assert sum(actual)==1
        d_1.check()
        if prev is not None:
            d_2.check()
        prev=nxt
        counts['kl_identities'] += 1+(i>0)

def check_kernel(p, phys, f, m):
    n = len(p)
    I = range(n)
    # Start from the scaling xi = p and derive the target nu. No nonlinear approximation.
    K = [[sum(phys[x]*f[(x+y)%n]*f[(x+z)%n] for x in I) ** m for z in I] for y in I]
    c = sum(K[y][z]*p[y]*p[z] for y,z in product(I,repeat=2))
    R = [[K[y][z]*p[y]*p[z]/c for z in I] for y in I]
    nu = [sum(row) for row in R]
    assert sum(nu)==1
    pair = [[Q(0)]*n for _ in I]
    marg = [Q(0)]*n
    for xs in product(I,repeat=m):
        a = [p[y]*prod(f[(x+y)%n] for x in xs) for y in I]
        wt = prod(phys[x] for x in xs)*sum(a)**2/c
        A = law(a)
        for y in I:
            assert 2**(6*m)*A[y]>=nu[y] and A[y]<=2**(6*m)*nu[y]
            marg[y]+=wt*A[y]
            for z in I:
                pair[y][z]+=wt*A[y]*A[z]
        counts['mixture_terms'] += 1
    assert pair==R and marg==nu
    # Gibbs identity for product reference and any symmetric input coupling.
    for d in [Q(0),Q(1,2),Q(1)]:
        pi = [[(1-d)*nu[y]*nu[z]+d*nu[y]*(y==z) for z in I] for y in I]
        # Verify the likelihood identity multiplicatively, before taking logs.
        for y,z in product(I,repeat=2):
            assert pi[y][z]/(nu[y]*nu[z]) == (
                  pi[y][z]/R[y][z]*K[y][z]/c*p[y]/nu[y]*p[z]/nu[z])
            counts['gibbs_terms'] += 1
    counts['couplings'] += 1

def check_lift(tau,p,phys,f,m):
    n=len(tau)
    I=range(n)
    nu = [sum(tau[t]*p[(o-t)%n] for t in I) for o in I]
    # A second mixture with prescribed nu. Every nonempty bipartition is used.
    b = sum(phys[x]*tau[t]*sum(p[y]*f[(x+t+y)%n] for y in I)**2
            for x,t in product(I,repeat=2))
    for mask in range(1,2**n-1):
        q = [[Q(3,4) if ((mask>>o)&1)==j else Q(1,4) for o in I] for j in range(2)]
        R1=R2=err=lo=hi=Q(0)
        weights = [[Q(0)]*n for _ in I]
        for sel in q:
            w = sum(nu[o]*sel[o] for o in I)
            A = [nu[o]*sel[o]/w for o in I]
            sigma = [tau[t]*sum(p[y]*sel[(y+t)%n] for y in I)/w for t in I]
            cond = [law([p[y]*sel[(y+t)%n] for y in I]) for t in I]
            for y,t in product(I,repeat=2):
                weights[t][y]+=w*sigma[t]*cond[t][y]
            for x in I:
                changed = [sum(cond[t][y]*f[(y+x+t)%n] for y in I) for t in I]
                base = [sum(p[y]*f[(y+x+t)%n] for y in I) for t in I]
                R1 += w*phys[x]*sum(sigma[t]*changed[t]**2 for t in I)
                R2 += w*phys[x]*sum(sigma[t]*base[t]**2 for t in I)
                err += w*phys[x]*sum(sigma[t]*(changed[t]-base[t])**2 for t in I)
                aa = sum(A[o]*f[(x+o)%n] for o in I)
                assert aa==sum(sigma[t]*changed[t] for t in I)
                lo += w*phys[x]*(aa-sum(sigma[t]*base[t] for t in I))**2
        assert all(weights[t][y]==tau[t]*p[y] for t,y in product(I,repeat=2))
        assert R2==b and R1-R2==err and 0<=lo<=err
        counts['tilts'] += 1

def scalar():
    for u in [1,10,1000,10**8,10**10,10**28]:
        for a in [10,20,40,80]:
            eta=Q(1,10**a)
            w=u/eta
            for H in [w**2,w**3,w**6,w**25]:
                delta=1/w**4
                assert 40*u*delta+Q(80*u,H)<=eta
                # H=w^2 need not have log2 H integer. Upper bound by bit length.
                def high(x):
                    return x.numerator.bit_length()
                assert delta+(1+6*high(H))/H+12*u/w**6<=3*eta
                assert 4*(10**5*w*high(w)+1)<= w*w
                for z in [16*eta*H, H, 5*H*u]:
                    m = z//(24*u)
                    assert m>=Q(z,48*u)
                    assert m*z/H - 4*m*eta - 6*m*m*u/H - 10*H*u/w**4 >= z*z/(200*H*u)
                    counts['recurrences']+=1
                m=H//w
                assert Q(10*H*u,w**4*m)+12*u/w**6<=eta
                r=Q(1,w**6)
                for s,t in product([Q(1),Q(2)],[r/8,r/4]):
                    q=(1+r)/(r-t/(s+t))
                    assert q<=4*w**6
                    eps=1/w**16
                    R=1/w**12
                    assert 2*R**2*(2/s+1/t+(1/t+2/s))<=eps
                    assert Q(1,q)*(eps+2*R**2/(s+t)+q*q*R**2/(2*(s+t)))<=3*eps
                    counts['lattice']+=1
    for n in range(1,100):
        e=[Q((3*i+2*n)%13-5,5+i) for i in range(2*n+1)]
        assert sum((2*n-i)*(e[i]-e[i+1]) for i in range(n,2*n)) == (
             n*e[n]+sum(e[:n+1])-sum(e[:2*n+1]))
        counts['triangular']+=1
    assert Q(998,1000)**17*16*Q(8,10)>Q(11,10)**17

if __name__=="__main__":
    for n in (2,3,4):
        for h in range(6):
            t=law([1+(h+j*j)%4 for j in range(n)])
            p=law([1+(2*h+3*j)%7 for j in range(n)])
            g=law([1+(3*h+j)%5 for j in range(n)])
            f=[Q(2+(2*j+h)%7,4) for j in range(n)]
            check_history(t,p,g)
            for m in range(1,5):
                check_kernel(p,g,f,m)
            check_lift(t,p,g,f,1)
    scalar()
    print(json.dumps(counts,sort_keys=True,indent=2))
