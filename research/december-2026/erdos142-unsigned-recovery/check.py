from itertools import combinations
from collections import defaultdict,Counter
def options(y,z,h):
    return {x for t in (-h,h) for x in [2*y-z+t,2*z-y+t]+([(y+z+t)//2] if (y+z+t)%2==0 else [])}
def free(S):
    return all((a+b)%2 or (a+b)//2 not in S for a,b in combinations(S,2))
c=Counter()
witness=None
for q in (5,7,11,13):
    n=5*q
    D=defaultdict(set)
    for y,z in combinations(range(n),2):
        if (y-z)%q==0:continue
        for h in range(q,2*n,2*q):
            U=[x for x in options(y,z,h) if 0<=x<n and x%q not in {y%q,z%q}]
            for x,u in combinations(sorted(U),2):
                D[x,u].add((y,z,h))
    for (x,u),rows in D.items():
        c['ambiguous_pairs']+=1
        if (x-u)%q==0:
            assert len({h for y,z,h in rows})==1
        else:
            assert len({tuple(sorted((y%q,z%q))) for y,z,h in rows})<=3
            B0={tuple(sorted((y%q,z%q))) for y,z,h in rows}
            assert all(len(set().union(*T))<6 for T in combinations(B0,3))
            if witness is None and q>=11:
                for T in combinations(sorted(rows),2):
                    B={v for y,z,h in T for v in (y,z)}
                    if len({h for y,z,h in T})==2 and len({v%q for v in B})==4 and free(B|{x}) and free(B|{u}):
                        witness=q,x,u,T
                        break
print(c,witness)
from random import Random
rng=Random(142)
for q in (31,61,127):
    A=[i+2*q*3**i for i in range(q)]
    rows={}
    for x,z in combinations(A,2):
        if (x-z)%2==0:continue
        y=A[((x+z)*pow(2,-1,q))%q]
        h=abs(x+z-2*y)
        assert h%q==0 and h%2 and h not in rows
        rows[h]={x,y,z}
    links={}
    for x in A:
        used=set()
        links[x]=[]
        for h,W in rows.items():
            if x in W and used.isdisjoint(W-{x}):
                y,z=sorted(W-{x})
                used.update([y,z])
                links[x].append((y,z,h))
    total=0
    for _ in range(100):
        rng.shuffle(A)
        known=set()
        for x in A:
            usable=[options(y,z,h) for y,z,h in links[x] if y in known and z in known]
            if len(usable)>=3:
                assert set.intersection(*usable[:3])=={x}
                total+=1
            known.add(x)
    print(q,len(rows),min(map(len,links.values())),total)

# CW. Order recovery on composite moduli
from itertools import permutations,combinations
from math import gcd
for k,q in [(k,101*103) for k in range(3,9)]:
    ratios={(i-j)*pow(l-j,-1,q)%q for i,j,l in permutations(range(k),3)}
    assert all(gcd(a-b,q)==1 for a,b in combinations(ratios,2))
    assert all(gcd(a*(a-1),q)==1 for a in ratios)
    checked=0
    for t in list(range(1,50))+[101,103,202,309]:
        W={i*t%q for i in range(k)}
        assert len(W)==k
        orders={(a,b) for a,b in permutations(W,2) if {(a+i*(b-a))%q for i in range(k)}==W}
        assert len(orders)==2
        checked+=1
    print(k,q,len(ratios),checked)

# CX, W=2, b=6
S=list(__import__('itertools').product(range(3),range(2),range(6)))
seen=set()
for b in range(8):
 X={(a,f,u):96*a+12*f+u+439*(2*u*u+(a==2)*(1+2*((b>>(u//2)&1)^f))) for a,f,u in S}
 B=set(X.values())
 assert len({x%439 for x in B})==36 and free(B)
 H=[]
 for t in range(2):
  used=set()
  for f in range(2):
   for u in range(t,6-t):
    w=((0,f,u-t),(1,f,u),(2,f,u+t))
    assert used.isdisjoint(w)
    used.update(w)
    x,y,z=map(X.get,w)
    h=x+z-2*y
    assert h in (439*(4*t+1),439*(4*t+3))
    H.append(h//439)
 assert Counter(H)=={1:6,3:6,5:4,7:4}
 seen.add(tuple(H))
assert len(seen)==8
print('CX',len(seen),len(H))
