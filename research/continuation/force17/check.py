import math, cmath
from fractions import Fraction as F
from itertools import combinations
from collections import Counter
from functools import lru_cache
assert __debug__
def aps(U):
    return [(x,y,2*y-x) for x,y in combinations(sorted(U),2) if 2*y-x in U]
def prime(n):
    return n>1 and all(n%d for d in range(2,math.isqrt(n)+1))

@lru_cache(None)
def free(u):
    for r in range(u,-1,-1):
        for A in combinations(range(u),r):
            if not aps(set(A)):return A

def matchings(n):
    E=aps(set(range(n)))
    def grow(U,t,j):
        if t: yield U,t
        for i in range(j,len(E)):
            if U.isdisjoint(E[i]):
                V=U.union(E[i])
                if len(aps(V))==t+1:yield from grow(V,t+1,i+1)
    yield from grow(set(),0,0)

# Numerical Fourier check plus exact combinatorial lift tests.
tested=pos=lifts=0
for n in range(3,17):
    p=next(p for p in range(2*n+1,4*n) if prime(p))
    roots=[cmath.exp(2j*math.pi*j/p) for j in range(p)]
    for U,s in matchings(n):
        z=len(U)
        G=[sum(roots[(x*a)%p] for x in U)/z for a in range(p)]
        assert abs(sum(G[t]**2*G[(-2*t)%p] for t in range(p))-p*(z+2*s)/z**3)<1e-10
        D=(n+2*((n-1)**2//4))/n**3-(z+2*s)/z**3
        b=D/(1/z+1/math.sqrt(n*z)+1/n)
        ref=[sum(roots[(x*t)%p] for x in range(n))/n for t in range(p)]
        a=max(range(1,p),key=lambda a:abs(G[a]-ref[a]))
        assert abs(G[a]-ref[a])+1e-12>=b
        tested+=1
        if b>0:pos+=1
        M0=math.ceil(4*math.pi/b) if b>0 else p+1
        for M in sorted({4,7,p,M0}):
            if M>p:continue
            L=(p+M-1)//M
            T=2*L-1
            u=1+(p-1-2*(L-1))//(2*T)
            J=free(u)
            bins=[{x for x in U if ((a*x)%p)*M//p==i} for i in range(M)]
            if M==M0:
                assert sum(abs(len(V)/z-sum(((a*x)%p)*M//p==i for x in range(n))/n) for i,V in enumerate(bins))>=b/2-1e-10
            for V in bins:
                if not V:continue
                for x,y,w in aps(V):V.remove(y)
                out={x+(pow(a,-1,p)*j*T)%p for x in V for j in J}
                assert len(out)==len(J)*len(V) and not aps(out)
                assert max(out)<n+p
                lifts+=1
print('matching cases, positive Fourier bounds, lifts',tested,pos,lifts)
# Exact affine variance via full enumeration
cnt=0
for p in (5,7,11,13):
    for M in range(2,p+1):
        base=Counter(M*x//p for x in range(p))
        for V in ([0],[0,1,3],list(range(0,p,2)),list(range(p))):
            v=len(V)
            total=0
            for a in range(1,p):
                for t in range(p):
                    c=Counter(M*((a*x+t)%p)//p for x in V)
                    total+=sum((p*c[y]-v*base[y])**2 for y in base)
            assert F(total,p*(p-1)*(p*v)**2)==F(p-v,v*(p-1))*(1-F(sum(i*i for i in base.values()),p*p))
            cnt+=1
print('affine variance',cnt)
# Exact bound with 4*pi replaced by 12 in these finite cases
cnt=0
for n in range(2,11):
    for mask in range(1,1<<n):
        V=[x for x in range(n) if (mask>>x)&1]
        v=len(V)
        for P in (2,3,5,8):
            for M in (2,3,4,7):
                left=F(0)
                for p in range(P,2*P+1):
                    if prime(p):
                        Y=Counter(x//p%M for x in V)
                        left+=max(0,F(sum(abs(M*Y[i]-v) for i in range(M)),M*v)-F(M,p))**2
                assert left*v<=4*M*P**2+12*n
                cnt+=1
print('digit inequalities',cnt)
M=128
for p in [3,5,7,11,13,17,19]:
    Y=Counter(x//p for x in range(M*p) if x%M<M//2)
    assert M-len(Y)==M//2-p+1
print('shared-frequency examples',7)
