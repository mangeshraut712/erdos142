from itertools import combinations
from collections import Counter
def words(A):
    return [frozenset((x,y,2*y-x)) for x,y in combinations(sorted(A),2) if 2*y-x in A]
def subsets(n):
    for i in range(1<<n):yield {x for x in range(n) if i>>x&1}
c=Counter()
for n in range(4,14):
    table=[(A,words(A)) for A in subsets(n)]
    g=max(len(A) for A,W in table if not W)
    # z=1/4, store four times the score.
    F=max(4*len(A)-3*len(W) for A,W in table)
    for E,W in table:
        if W or not E:continue
        u=len(E)
        for h in range(1,n,2):
            if max(E)+h>=n:continue
            R={x+h for x in E}
            if E&R:continue
            M=words(E|R)
            m=len(M)
            defects=Counter(abs(x+z-2*y) for x,z in combinations(E,2) for y in E)
            assert m==2*defects[h]+defects[2*h]
            L=Z=0
            for S in [E,R]:
                counts=Counter(next(iter(w&S)) for w in M if len(w&S)==1)
                L+=sum(counts[x]<=1 for x in S)
                Z+=sum(counts[x]==0 for x in S)
            assert 4*u-m<=L+Z
            assert L*L<=2*(F-4*u)*(L+2*m)
            assert Z*Z<=2*(g-u)*(Z+2*m)
            c['cases']+=1
            c['no_odd']+=not defects[h]
            c['both']+=bool(defects[h]*defects[2*h])
print(c)

# DC modular offset tests
from itertools import product
from collections import Counter
def dd(v):
    return tuple(a-2*b+c for a,b,c in zip(v,v[1:],v[2:]))
def det(u,v):return u[0]*v[1]-u[1]*v[0]
def rank(rows):
    from fractions import Fraction
    B={}
    for row in rows:
        v=list(map(Fraction,row))
        for j in sorted(B):
            v=[x-v[j]*y for x,y in zip(v,B[j])]
        if any(v):
            j=next(i for i,x in enumerate(v) if x)
            B[j]=[x/v[j] for x in v]
    return len(B)
c=Counter()
bad=[dd(v) for v in product((0,1),repeat=4) if len(set(v))>1]
for p in [3,5,7,11]:
 for s in range(p):
  for a in range(1,p):
   for r in range(4,13):
    seq=[(s+j*a)%p for j in range(r)]
    cols=[dd([int(x==i) for x in seq]) for i in range(1,p)]
    assert rank(zip(*cols))==min(p-1,r-2)
    c['ranks']+=1
for p,T in [(3,8),(5,6),(7,4)]:
 # q=211, shifted copies of residue zero
 q=211
 maps=[[(s+j*a)%p for j in range(5)] for s in range(p) for a in range(1,p)]
 fibers=[Counter() for w in maps]
 for t in product(range(T),repeat=p-1):
    offsets=[0]+[i+p*t[i-1] for i in range(1,p)]
    c['tuples']+=1
    for w,F in zip(maps,fibers):
        F[dd([offsets[i] for i in w])]+=1
    if any(any(det(dd([offsets[i] for i in w[:4]]),b)==0 for b in bad) for w in maps):continue
    c['good']+=1
    for w in maps:
        # Construct a physical AP with those layer indices.
        step=q*(w[1]-w[0])%p
        Y=[q*(p*T+w[0])+j*step for j in range(5)]
        X=[y-q*offsets[i] for y,i in zip(Y,w)]
        assert all(x%p==0 for x in X) and len({x%q for x in X})==5
        assert not any(det(dd(X),b)==0 for b in bad)
        c['windows']+=1
 assert all(max(F.values())<=T**(p-1-min(3,p-1)) for F in fibers)
print(c)
