from itertools import product, combinations
from fractions import Fraction as F
from functools import lru_cache
from collections import Counter
from math import isqrt
assert __debug__

def aps(X,k=3):
    return {(x,y-x) for x,y in combinations(sorted(X),2)
            if all(x+i*(y-x) in X for i in range(2,k))}
@lru_cache(None)
def rank(n,k):
    return next(j for j in range(n,-1,-1) if any(not aps(set(x),k) for x in combinations(range(n),j)))
@lru_cache(None)
def sets(n,k):
    E=[(sum(1<<(x+i*b) for i in range(k)),b) for x,b in aps(range(n),k)]
    out=[]
    for U in range(1,1<<n):
        if U.bit_count()%k:continue
        labels=[(w,b) for w,b in E if U&w==w]
        if len(labels)*k!=U.bit_count():continue
        union=0
        for w,b in labels:union|=w
        if union==U:out.append((U,labels))
    return out
runs=regions=strong=0
for n in range(3,17):
    for k in range(3,7):
        h=k-1
        for U,E in sets(n,k):
            s=len(E); freq=Counter(b for w,b in E)
            rem=sum(v*sum(count for d,count in freq.items() if b%d==0) for b,v in freq.items())
            assert rem<=max(freq.values())*s*max(sum(b%i==0 for i in range(1,b+1)) for b in freq)
            for d in range(1,n+2):
                J=(U&~(U<<d)).bit_count()
                assert (s-freq[d])<=h*(J-s) and J<=k*s-h*freq[d]
                runs+=1
                div=sum(b%d==0 for w,b in E)
                for S in (range(1<<n) if n<=10 else [U]):
                    runmask=S&~(S<<d)
                    J=runmask.bit_count()
                    assert abs(J-(U&~(U<<d)).bit_count())<=(S^U).bit_count()
                    size=(S&U).bit_count()
                    charge=max(h*size,k*(size-div))
                    cost=0
                    while runmask:
                        j=runmask&-runmask;runmask-=j
                        length=0
                        while j&S:
                            length+=1;j<<=d
                        cost+=rank(length,k)
                    assert charge<=k*cost
                    regions+=1
                    for Q in range(2,n+1):
                        if n%Q:continue
                        m=n//Q
                        for a in (2,3,6):
                            assert 2**a * charge*m <= k*rank(m,k)*(3**a*S.bit_count()+m*J)
                            strong+=1
print('runs, region costs, stronger inequalities',runs,regions,strong)
assert F(96*60)-F(729*60,20)==3573
assert (F(50)+F(729,20))/(96-F(32,10))==F(1729,1856)

# Small analogues with the same no-carry constraints; base >=6(a-1)+1.
def test(t,R,d,a,B):
    assert len(R)==rank(t,3) and not aps(R)
    W=9*B**d;M=3*W;n=4*t*t*M
    D={}
    for v in product(range(a),repeat=d):
        D.setdefault(sum(i*i for i in v),[]).append(sum(x*B**i for i,x in enumerate(v)))
    A=max(D.values(),key=len)
    starts={(4*t*M*y+2*t*x+r, 2*t*(W+x)) for y,x,r in product(R,A,R)}
    U={x+i*b for x,b in starts for i in range(3)}
    assert len(U)==3*len(starts) and max(U)<n and aps(U)==starts
    assert Counter(b for x,b in starts)==Counter({2*t*(W+x):len(R)**2 for x in A})
    free={4*t*M*y+2*t*x+r for y,x,r in product(R,[0,1,3,4,9,10,12,13],R)}
    assert not aps(free)
    for b in {b for x,b in starts}:
        assert sum(x-b not in U for x in U)>=len(starts)+(len(starts)-len(R)**2)/2
    print('construction',t,d,a,'sites',len(U),'steps',len(A),'repeats',len(R)**2)
test(5,{0,1,3,4},3,3,32)
test(8,{0,1,3,4},4,2,16)
assert (0,4) in aps({0,1,3,4,8})  # Intentionally invalid low set
R9=next(set(V) for V in combinations(range(9),rank(9,3)) if not aps(V))
print('maximum low set for 9',sorted(R9))
test(9,R9,3,8,2**35)
