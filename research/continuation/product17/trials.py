"""Private reference implementation. Successive prefixes use fixed parameters."""
from fractions import Fraction as F
from itertools import combinations
from math import ceil,prod

def inverse(y,b):
    if y<=0: return F(1)
    if y>=2*b: return F(0)
    j=int(y)
    return (1-(y-j)/2)/2**j

def params(n,k):
    assert n>=1 and k>=3
    b=(2*n-1).bit_length()
    L=(2*b-1).bit_length()
    root=next(x for x in range(1,b+1) if x**(k-1)>=b)
    return b,L,2**k*b**(4*(k-1)),F(root*L**6,b**4)

def edges(n,k):
    return [tuple(range(i,i+k*d,d)) for d in range(1,n) for i in range(n-(k-1)*d)]

def score(w,E,H):
    return sum(w,F(0))-sum((prod(w[i] for i in e) for e in E),F(0))/H

def trial(n,k,E,T,par):
    b,L,H,q=par
    a=F(1,L**2)
    links=[0]*n
    for e in E:
        missed=set(e)-T
        if not missed:
            for i in e: links[i]+=1
        elif len(missed)==1:
            links[missed.pop()]+=1
    v=[d/q**(k-1) for d in links]
    return [inverse((max(d+a*H,d/(1-a))/H-1)*L,b) for d in v]

def statistic(N,k):
    par=params(N,k)
    b,L,H,q=par
    if q>=1 or L**2<2: return F(1)
    best=F(0)
    for n in range(1,N+1):
        E=edges(n,k)
        cap=min(n,ceil(8*q*(2*best+1)))
        best=F(1)
        for s in range(cap+1):
            for T in combinations(range(n),s):
                best=max(best,score(trial(n,k,E,set(T),par),E,H))
    return best

if __name__=="__main__":
    # Deliberately smaller penalties exercise the kernel of the trial outside
    # the uninformative finite regime of the asymptotic parameters.
    total=0
    for k in range(3,6):
        n=8
        E=edges(n,k)
        for par in [(32,6,9,F(1,2)),(32,6,40,F(1,3))]:
            b,L,H,q=par
            C=max(score([(m>>i)&1 for i in range(n)],E,H) for m in range(1<<n))
            for m in range(1<<n):
                T={i for i in range(n) if m>>i&1}
                w=trial(n,k,E,T,par)
                for i in range(n):
                    d=sum(i in e and set(e)-{i}<=T for e in E)/q**(k-1)
                    upper=max(d+F(H,L**2),d/(1-F(1,L**2)))
                    assert w[i]==inverse(L*(upper/H-1),b)
                assert score(w,E,H)<=C
                total+=1
        assert statistic(1,k)==1
    print("synthetic trials",total)
