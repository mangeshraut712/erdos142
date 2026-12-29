"""Compare actual simultaneous residue tests and product descent at small lengths."""
from fractions import Fraction as Q
from math import prod
from itertools import combinations
from pairs import T
from catalog import bits,rank
from shifts import families
from functools import lru_cache
def free(mask,n):
    for i in bits(mask):
        if any((mask>>((i+h)%n))&(mask>>((i+2*h)%n))&1 for h in range(1,n)):return False
    return True
@lru_cache(None)
def cyc(n):
    for k in range(rank[n],0,-1):
        for a in combinations(range(1,n),k-1):
            if free(1+sum(1<<x for x in a),n):return k
def score(n,v):
    if n<3:return Q(n)
    return max(j-g/v for j,(g,b) in enumerate(T[n]))
def run():
    # Check the scale-free induction with an independent finite menu in
    # place of the smooth weight. This does not sample the asymptotic selection.
    prices=[Q(1),Q(8,3),Q(36,5),Q(20,3),Q(11),Q(22)]
    total=chains=trials=strict=0
    for n in range(2,24):
        for p in range(2,n+1):
            for v in prices:
                assert cyc(p)*score(n//p,v)<=score(n,v)
                assert cyc(p)*rank[n//p]<=rank[n]
                total+=1
    for w in [2,5,10,30]:
        G={n:max(score(n,v)/(1+v/w) for v in prices) for n in range(1,24)}
        def explore2(n0,n,ratio2,ret,P,T):
            nonlocal chains
            assert n==n0//P and (cyc(P) if P>1 else 1)**2*ret**(2*T)<=ratio2
            assert G[n]*rank[n0]>=G[n0]*rank[n]*ret**T
            chains+=1
            for p in range(2,n+1):
                k=n//p
                R2=min(Q(rank[n],rank[k])**2,p*cyc(p))
                if R2*G[k]**2>=ret**2*G[n]**2:
                    explore2(n0,k,ratio2*R2,ret,P*p,T+1)
        for n in range(2,24):
            for f in (Q(1,2),Q(3,4),Q(9,10),Q(99,100)):explore2(n,n,Q(1),f,1,0)
    for n,B,v,e in families():
        C=B.bit_count()-e/v
        for p in range(2,min(11,n)+1):
            k=n//p
            r=min(Q(rank[n],rank[k])**2,p*cyc(p))
            b=score(k,v)
            for j in [None,*bits(B)]:
                U=B if j is None else B^(1<<j)
                m=U.bit_count()
                from catalog import count
                slack=C-(m-count(U)/v)
                s=max(i for i in range(p+1) if i*i<=r)
                sizes=sorted((sum(x%p==i for x in bits(U)) for i in range(p)),reverse=True)
                outside=sum(sizes[s:])
                assert C-s*b<=outside+slack+p
                trials+=1
                strict+=int(C**2>r*b*b)
    print('copy bounds',total,'descent prefixes',chains,'row tests',trials,'with strict gap',strict)
if __name__=='__main__':run()
