from itertools import combinations
from collections import Counter
def words(A,k):
    return [tuple(x+i*(y-x) for i in range(k)) for x,y in combinations(sorted(A),2)
            if all(x+i*(y-x) in A for i in range(2,k))]
def subsets(n):
    for i in range(1<<n):yield {x for x in range(n) if i>>x&1}
c=Counter()
for k in range(4,9):
 for n in range(k,14):
    table=[(A,words(A,k)) for A in subsets(n)]
    g=max(len(A) for A,W in table if not W)
    F=max(4*len(A)-3*len(W) for A,W in table)
    for E,W in table:
        if W or not E:continue
        u=len(E)
        for h in range(1,n,2):
            if max(E)+h>=n:continue
            R={x+h for x in E}
            if E&R:continue
            M=words(E|R,k)
            m=len(M)
            L=Z=0
            S1=J=0
            for S in [E,R]:
                counts=Counter()
                for w in M:
                    v=set(w)&S
                    if len(v)==1:
                        counts.update(v)
                        S1+=1
                    if len(v)>=2:J+=1
                L+=sum(counts[x]<=1 for x in S)
                Z+=sum(counts[x]==0 for x in S)
            assert J==2*m-S1
            assert 4*u-S1<=L+Z
            assert L*L<=2*(F-4*u)*(L+2*J)
            assert Z*Z<=2*(g-u)*(Z+2*J)
            c['cases']+=1
            if any(abs(x+z-2*y)==h for x,z in combinations(E,2) for y in E):continue
            assert all(all((w[i] in E)!=(w[i+1] in E) for i in range(k-1)) for w in M)
            c['clean']+=1
            c[k]+=m
            p=k//2
            D=g-u
            if D==0:raise AssertionError
            if p*D<=(p-1)*u:
                assert m*p**p*D**(p-1)>=(p-1)**(p-1)*u**p
            if p==2:assert 2*D*m>=u*(u-D)
            if p*D<=(p-1)*u and k%2:
                assert m*p**p*D**(p-1)*((p-1)*u+p*D)>=2*(p-1)**p*u**(p+1)
from random import Random
rng=Random(142)
for k in range(4,9):
 for _ in range(300):
    q=13
    E={i+q*rng.randrange(5) for i in range(q)}
    seen=set()
    for h in range(q,8*q,2*q):
        R={x+h for x in E}
        for w in words(E|R,k):
            if any((w[i] in E)==(w[i+1] in E) for i in range(k-1)):continue
            s=tuple(x if x in E else x-h for x in w[::2])
            assert s not in seen
            seen.add(s)
            c['anchors']+=1
print(c)

# DD
from itertools import product,permutations
def diff(v):
 return tuple(x+z-2*y for x,y,z in zip(v,v[1:],v[2:]))
def binary(v):
 x=diff(v)
 return any(any(y) and all(a*d==b*c for a,b in zip(x,y) for c,d in zip(x,y))
            for y in map(diff,product(range(2),repeat=len(v))))
for p in permutations(range(3)):
 v=p+p+p[:1]
 assert binary(v[:4]) and any(not binary(v[i:i+5]) for i in range(3))
assert len({diff(p+p[:1]) for p in permutations(range(3))})==6
assert binary((0,1,2,0,1,2))
# q=101, physical starts chosen to keep source entries nonnegative
from collections import Counter
c=Counter()
for r in range(5,11):
 seen={}
 for t in range(1,12):
  if t%3==0:continue
  for j in range(3):
   for b in range(1,30):
    if b%3==0:continue
    Y=tuple(3012+101*t*j+i*b for i in range(r))
    P=tuple((y*pow(101*t,-1,3))%3 for y in Y)
    X=tuple(y-101*t*p for y,p in zip(Y,P))
    assert all(x%3==0 for x in X)
    assert len({x%101 for x in X})==r
    assert max(map(abs,diff(X)))==303*t
    k=min(X,X[::-1])
    assert k not in seen
    seen[k]=(t,Y)
    c[r]+=1
print(c)
