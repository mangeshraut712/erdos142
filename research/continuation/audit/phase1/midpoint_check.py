"""Rational regressions for the finite midpoint inequality and its proof.
Use the exact lower median of the midpoint counts in the test. This bypasses
the external size of an interval needed to guarantee a specified threshold.
"""
from fractions import Fraction as Q
from itertools import product
from random import Random
import json

if not __debug__:
    raise SystemExit("Enable Python assertions.")
def check(N,p,f):
    G=range(N)
    half=(N+1)//2
    assert N%2 and sum(f)==N and sum(p)==1
    F=[sum(p[y]*f[(x+y)%N] for y in G) for x in G]
    mid=[sum(p[y]*p[z]*f[(t+(y+z)*half)%N] for y,z in product(G,repeat=2)) for t in G]
    assert sum(F)==sum(mid)==N
    cnt=0
    for K in set(F):
        if not K: continue
        B={x for x in G if F[x]>=K}
        b=Q(len(B),N)
        assert K*b<=1
        D=[Q(sum((a+i)%N in B and (a-i)%N in B for i in G),N) for a in G]
        theta=sorted((D[x] for x in B),reverse=True)[(len(B)-1)//2]
        Bs={x for x in B if D[x]>=theta}
        assert theta>0 and 2*len(Bs)>=len(B)
        V=[sum((p[y] for y in G if (s-y)%N in B),Q()) for s in G]
        gamma=K*b*theta/16
        good={y for y in G if 4*sum(V[(x+y)%N]<gamma for x in B)<=N*theta}
        assert 1-sum(p[y] for y in good)<=K*b/4
        DV=[sum(V[(a+i)%N]*V[(a-i)%N] for i in G)/N for a in G]
        assert all(DV[(x+y)%N]>=theta*gamma*gamma/2 for x in Bs for y in good)
        lhs=sum(f[s]*DV[s] for s in G)/N
        rhs=sum(mid[(a+c)*half%N] for a in B for c in B)/(N*N)
        z=K**3*b**3*theta**3/2048
        assert lhs==rhs and lhs>=z
        assert any(D[t]>=z/2 and mid[t]>=z/(4*b) for t in G)
        cnt+=1
    return cnt

def run():
    r=Random(12811)
    ans={}
    for N in [1,3,5,7,9,15]:
        tries=0
        for _ in range(16):
            p=[r.randrange(0,5) for _ in range(N)]
            f=[r.randrange(0,5) for _ in range(N)]
            if not sum(p) or not sum(f):continue
            tries+=check(N,[Q(t,sum(p)) for t in p],[Q(t*N,sum(f)) for t in f])
        ans[N]=tries
    return ans
if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))

