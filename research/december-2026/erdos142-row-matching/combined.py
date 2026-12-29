from itertools import combinations
from functools import lru_cache
from random import Random
from collections import Counter
rng=Random(143)
c=Counter()
def test(rows):
    n=len(rows)
    masks={}
    for i,(h,W) in enumerate(rows):
        for a in [(h,x) for x in W]+[(None,p) for p in combinations(sorted(W),2)]:
            masks[a]=masks.get(a,0)|(1<<i)
    @lru_cache(None)
    def dp(S):
        if not S:return {0:0}
        out={}
        for B in set(masks.values()):
            if not B&S&-S:continue
            T=S&B
            while T:
                if T&S&-S:
                    for w,v in dp(S^T).items():
                        a=w+max(0,T.bit_count()-2)
                        out[a]=min(out.get(a,n+1),1+v)
                T=(T-1)&S&B
        return out
    f=dp((1<<n)-1)
    c['families']+=1
    for b in range(1,f[0]-min(f.values())+1):
        w=min(w for w in f if f[w]<=f[0]-b)
        assert w<=2*b and f[w]==f[0]-b
        c['thresholds']+=1
        c['tight']+=w==2*b
for k in range(3,8):
    for _ in range(120):
        test([(rng.randrange(4),rng.sample(range(3*k),k)) for i in range(9)])
print(c)

# DE: pair paths, run covers and priorities
from itertools import combinations
from collections import Counter
from random import Random
rng=Random(142)
def words(A,k):
 for x,y in combinations(sorted(A),2):
    if all(x+i*(y-x) in A for i in range(2,k)):yield x,y-x
c=Counter()
for k in range(3,9):
 for trial in range(200):
    q=19
    A={i+q*rng.randrange(2) for i in range(q)}
    while W:=list(words(A,k)):A.remove((lambda x,d:x+d*rng.randrange(k))(*rng.choice(W)))
    R={x%q:x for x in A}
    N=rng.randrange(64,77)
    V={}
    for x,z in combinations(sorted(A),2):
        d=z-x
        if d%2==0:continue
        y=R.get(((x+z)*10)%q)
        if y is None:continue
        s=2*y-x-z
        h=abs(s)
        b=2*x+h*(s>0)
        if h in (q,3*q) and b+2*d<N:V[x,d]=y,h,b
    succ={(x,d):(y,d) for (x,d),(y,h,b) in V.items() if (y,d) in V}
    assert len(set(succ.values()))==len(succ)
    found=set()
    seen=set()
    for a in V.keys()-set(succ.values()):
        x,d=a
        y,h,b=V[a]
        L=2
        while a:
            assert a not in seen and V[a][1:]==(h,b+(L-2)*d)
            seen.add(a)
            L+=1
            a=succ.get(a)
        assert L<=2*k-2
        if L<k:continue
        c['paths']+=1
        c['maximal']+=L==2*k-2
        for i in range(L-k+1):found.add((h,b+i*d,d))
    assert seen==V.keys()
    actual=set()
    for h in [q,3*q]:
        Y={2*x+j*h for x in A for j in range(2) if 2*x+j*h<N}
        actual.update((h,b,d) for b,d in words(Y,k))
    assert actual==found
    c['words']+=len(found)
    c['cases']+=1
print(c)
for k in range(3,8):
 for L in range(k,2*k-1):
    # Compress every possible local payment pattern for this chain.
    rows=[((1<<k)-1)<<i for i in range(L-k+1)]
    for mask in range(1<<L):
        left=mask&rows[0]
        right=mask&rows[-1]
        cut=((1<<(left.bit_length()-1)) if left else 0)|(right&-right)
        assert all(bool(mask&w)==bool(cut&w) for w in rows)
        c['masks']+=1
print(c)
from itertools import permutations
from fractions import Fraction as F
from math import factorial
for _ in range(50):
    V=range(6)
    C={frozenset(rng.sample(V,rng.randint(1,4))) for i in range(8)}
    avg=F(sum(len({next(x for x in P if x in S) for S in C}) for P in permutations(V)),factorial(6))
    cost=0
    for x in V:
        poly=Counter({0:1})
        for S in C:
            if x in S:
                for i,b in list(poly.items()):poly[i+len(S)-1]-=b
        cost+=1-sum(F(b,i+1) for i,b in poly.items())
    assert avg<=cost<=len(C)
print('priority checks',50)
