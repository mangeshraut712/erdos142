from itertools import combinations
from collections import Counter
from fractions import Fraction as F
assert __debug__
stats=Counter()
def trim(E):
    rest=list(E);z=0
    while True:
        pair=next(((a,b) for a,b in combinations(rest,2) if a&b),None)
        if pair is None:break
        a,b=pair
        z|=(a&b)&-(a&b)
        rest.remove(a);rest.remove(b)
    return z
def rk(n,k):
    if n<k:return n
    edges=[sum(1<<(i+j*d) for j in range(k)) for d in range(1,(n-1)//(k-1)+1) for i in range(n-(k-1)*d)]
    return max(b.bit_count() for b in range(1<<n) if all(f&b!=f for f in edges))
from functools import lru_cache
rk=lru_cache(None)(rk)
def rank(p):
    j,s=divmod(N,p)
    return (p-s)*rk(j,k)+s*rk(j+1,k)
seen=False
for k in (3,4):
 for N in range(6,17):
    edges=[(sum(1<<(i+j*d) for j in range(k)),d) for d in range(1,(N-1)//(k-1)+1) for i in range(N-(k-1)*d)]
    for a in range(2,N+1):
        for b in range(a,N+1):
            assert b*rank(a)>=a*rank(b)
            stats['interpolation']+=1
    primes=[p for p in [2,3,5,7,11,13] if p<=N]
    masks=range(1<<N)
    counts=[sum((b&f)==f for f,d in edges) for b in masks]
    for t in (2,3,4,5,6,8):
        top=max(t*b.bit_count()-counts[b] for b in masks)
        for b in masks:
            if t*b.bit_count()-counts[b]!=top:continue
            stats['optimizers']+=1
            old=[(f,d) for f,d in edges if f&b==f]
            for p in primes:
                E=[f for f,d in old if d%p==0]
                z=trim(E)
                rem=[f for f in E if not f&z]
                assert not any(x&y for x,y in combinations(rem,2))
                slack=len(E)+rank(p)-b.bit_count()
                assert z.bit_count()<=slack and len(E)-len(rem)<=2*slack
                stats['trim']+=1
            for P in combinations(primes,2):
                hit=[f for f,d in old if any(d%p==0 for p in P)]
                z=0
                for f in hit:z|=f&-f
                assert all(f&z for f in hit)
                assert (b^z).bit_count()<=min(map(rank,P))
                assert top-(t*(b^z).bit_count()-counts[b^z])<=(t-1)*len(hit)
                stats['joint']+=1
                if not seen and b.bit_count()==min(j.bit_count() for j in masks if t*j.bit_count()-counts[j]==top) and all(any(d%p==0 and d%q for f,d in old) for p,q in (P,P[::-1])):
                    for (u,d),(v,e) in combinations(old,2):
                        if d!=e or u&v or any(f&~(u|v)==0 for f in hit):continue
                        Z=0
                        for f in hit:
                            a=f&~(u|v); Z|=a&-a
                        print('protectable pair',N,k,t,P,b,top,d,u,v,Z)
                        seen=True;break
print(stats)
scores={a:5*a.bit_count()-sum(all(a>>j&1 for j in range(i,i+2*d+1,d)) for d in range(1,4) for i in range(8-2*d)) for a in range(256)}
print('N8 t5',[(a,s) for a,s in scores.items() if s>=29])
assert scores[239]==max(scores.values())==29
assert scores[231]==28
assert {a for a in scores if scores[a]==29}=={239,247}
assert all(scores[a]<=29 for a in range(256))
for k in (3,4):
    ratios=[]
    for n in range(k,17):
        edges=[sum(1<<(i+j*d) for j in range(k)) for d in range(1,(n-1)//(k-1)+1) for i in range(n-(k-1)*d)]
        top=max(2*a.bit_count()-sum(a&f==f for f in edges) for a in range(1<<n))
        assert top*(k-1)<=(2*k-1)*rk(n,k)
        ratios.append((F(top,2*rk(n,k)),n))
    print('k',k,'largest C2/r and last length through 16',max(ratios))
