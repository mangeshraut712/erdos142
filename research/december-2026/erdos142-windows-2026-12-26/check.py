from collections import Counter
from functools import lru_cache
C=Counter()
@lru_cache(None)
def edges(k,n):
    return [(sum(1<<(x+j*d) for j in range(k)),d) for d in range(1,n) for x in range(n-(k-1)*d)]
@lru_cache(None)
def rank(k,n):
    for h in range(n,-1,-1):
        for b in range(1<<n):
            if b.bit_count()==h and all(b&f!=f for f,d in edges(k,n)): return h
def test(k,N,B,l,Q):
    m=B.bit_count()
    r=rank(k,l)
    E=max([0]+[N*rank(k,t)-m*t for t in range(l,2*l)])
    F=[d for f,d in edges(k,N) if B&f==f]
    I=[x for x in range(2*Q*l,N-2*Q*l) if B>>x&1]
    cost=miss=hit=0
    for q in range(1,Q+1):
        # Delete the first point from each relevant original progression.
        U=B
        tq=0
        for f,d in edges(k,N):
            if B&f==f and d%q==0 and (k-1)*d<=(2*l-2)*q:
                U &= ~(f&-f)
                tq+=1
        cost+=tq
        found=set()
        for a in range(l):
            deficit=0
            for i in range(q):
                row=range(i,N,q)
                z=l+a
                end=len(row)-l-(len(row)-z-l)%l
                assert l<=len(row)-end<2*l and end>=z
                for start in range(z,end,l):
                    x=row[start]-q
                    A=sum((U>>y)&1 for y in row[start:start+l])
                    assert A<=r
                    deficit+=r-A
                    if x in I:
                        assert x not in found
                        found.add(x)
                        if U>>x&1 and not (B>>(x+q*l)&1):
                            assert A<r
                            C['charged']+=1
            assert N*l*deficit<=N*max(0,N*r-m*l)+2*q*l*E+N*l*tq
            C['partitions']+=1
        assert found==set(I)
        hit+=sum((B>>(x+q*l))&1 for x in I)
    el=sum(d%l==0 for d in F)
    assert hit<=len(I)*rank(k,Q)+Q*el
    lhs=len(I)*(Q-rank(k,Q))
    rhs=Q*el+Q*max(0,N*r-m*l)+l*Q*(Q+1)*E/N+(l+1)*cost
    assert N*lhs<=N*(Q*el+Q*max(0,N*r-m*l)+(l+1)*cost)+l*Q*(Q+1)*E
    C['cases']+=1
    if not F:C['free']+=1
    if lhs>0:C['positive lhs']+=1
for N in range(5,14):
    for k in range(3,6):
        for l in range(1,(N-1)//4+1):
            for Q in range(1,(N-1)//(4*l)+1):
                for B in range(1<<N): test(k,N,B,l,Q)
from random import Random
rng=Random(142)
for _ in range(4000):
    k=rng.randrange(3,7)
    l=rng.randrange(1,6)
    Q=rng.randrange(k,10)
    N=4*Q*l+rng.randrange(1,18)
    B=rng.getrandbits(N)
    if rng.randrange(2):
        for f,d in edges(k,N):
            if B&f==f:B&=~(f&-f)
    test(k,N,B,l,Q)
print(C)
