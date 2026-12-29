"""All joint types for the reflected certificate on small maximum sets."""
from collections import Counter
from pathlib import Path
def triples(x):
    return any(x&(x>>d)&(x>>(2*d)) for d in range(1,x.bit_length()//2+1))
r={}
for line in Path('base3').read_text().splitlines():
    k,n,m,e,x=map(int,line.split())
    if e==0:r[n]=m
C=Counter();best={}
for n in range(2,17):
    for X in range(1<<n):
        if X.bit_count()!=r[n] or triples(X):continue
        A=[i for i in range(n) if X>>i&1]
        for mods in ((3,5),(3,7),(3,5,7)):
            T=list(set((x%2,)+tuple(x%p for p in mods) for x in A))
            m=len(T)
            masks=[sum(1<<x for x in A if (x%2,)+tuple(x%p for p in mods)==t) for t in T]
            for h in (1,3,5):
                s=2*(n-1)+h
                forb=set()
                for i,a in enumerate(T):
                    for j,b in enumerate(T):
                        if a[0]>=b[0]:continue
                        for l,d in enumerate(T):
                            if all((a[t]+2*d[t]+b[t]-s)%p==0 for t,p in enumerate(mods,1)):
                                forb.add((1<<i)|(1<<j)|(1<<l))
                for U in range(1<<m):
                    C['type_subsets']+=1
                    if any(U&F==F for F in forb):continue
                    Y=sum(M for i,M in enumerate(masks) if U>>i&1)
                    Z=sum((1<<(2*x))+(1<<(2*(n-1-x)+h)) for x in A if Y>>x&1)
                    assert not triples(Z)
                    for N in [2*n-1,2*n]:
                        loss=2*(r[n]-Y.bit_count())+(Z>>N).bit_count()
                        assert loss>=2*r[n]-r[N]
                        best[N]=min(best.get(N,loss),loss)
                        C['loss_comparisons']+=1
                        C['tight']+=loss==2*r[n]-r[N]
from fractions import Fraction as F
for N in range(6,33):
    H=8*((2*N-1).bit_length())**8
    # The full interval wins since every degree is below H.
    score=N-F(((N-1)**2)//4,H)
    for Q in (2,4,8,16):
        if Q>=N or (N+Q-1)//Q<2:continue
        mult=1;n=N;estimate=r[N]
        while mult<Q:
            estimate+=mult*best[n]
            mult*=2;n=(n+1)//2
        assert estimate>=Q*r[n]
        for eps in [F(1,50),F(1,5),F(1,2)]:
            if (1+eps)*Q>N:continue
            for eta in [F(1,5),F(1,2),F(4,5)]:
                c=eta*(score-r[N])
                C['chains']+=1
                if (1+eps)*estimate>=score-c:continue
                C['passes']+=1
                for p in range(2,N+1):
                    if any(p%j==0 for j in range(2,p)):continue
                    if p*((Q+p-1)//p)>(1+eps)*Q:continue
                    a,b=divmod(N,p)
                    assert b*r[a+1]+(p-b)*r[a]<score-c
                    C['certified_prime_cases']+=1
print(dict(C))
