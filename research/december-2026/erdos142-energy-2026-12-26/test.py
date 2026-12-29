from itertools import product
from random import Random
from collections import Counter
rng=Random(142)
C=Counter()
def test(A,L,K):
    n=len(A); Q=4*K; h=L+K
    F=[n*x-sumA for sumA in [sum(A)] for x in A]
    # Exact integer discrepancies, scaled by n.
    E=0
    for q in range(1,Q+1):
        for r in range(q):
            prefix=[0]
            for x in F[r::q]: prefix.append(prefix[-1]+x)
            low=0
            for j in range(L,len(prefix)):
                low=min(low,prefix[j-L])
                E=max(E,prefix[j]-low)
    G=[x if Q*L<=i<n-Q*L else 0 for i,x in enumerate(F)]
    V=sum(x*x for x in G)
    energy=0
    for q in range(1,Q+1):
        second=0
        for r in range(q):
            vals=G[r::q]
            T=sum(F[r::q])
            assert T<=E
            plus=[0]*h; minus=[0]*h
            for i in range(1-K,len(vals)):
                y=sum(vals[max(i,0):i+K])
                second+=y*y
                plus[i%h]+=max(0,y-E)
                minus[i%h]+=max(0,-y-E)
            assert max(plus+minus)<=E-T
            C['rows']+=1
        assert second<=2*(n+K*q)*E*E+4*h*q*q*E*E
        energy+=second
    assert 2*energy>=K*K*V
    if n>=4*Q*Q*h:
        assert Q*V<=96*n*E*E
        C['large']+=1
    C['cases']+=1
for n in range(9,14):
    for a in product((0,1),repeat=n):test(a,1,1)
for K,L in [(1,2),(2,2),(3,1),(4,1),(6,2),(6,7)]:
    n=4*(4*K)**2*(L+K)
    for _ in range(4):
        test([rng.choice((0,0,0,2,3)) for x in range(n)],L,K)
    test([int(i%7 in (0,2,3)) for i in range(n)],L,K)
print(C)
