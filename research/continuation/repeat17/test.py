from itertools import product
from collections import Counter
assert __debug__
roles=list(product(range(4),repeat=3))
def shifts(r):
    return [(x,y,z) for x,y,z in product(*(range(-i,3-i) if i!=3 else [0] for i in r))
            if x+z==2*y and x!=y]
for r in roles:
    V=shifts(r)
    for v in V:
        assert 0 in v and abs(v[1]-v[0]) in (1,2)
    if not V:assert r.count(1)<=2*r.count(3)
    if 3 not in r:assert bool(V)==(r not in ((0,2,0),(2,0,2)))
assert not shifts((1,1,3))
print('role patterns',len(roles),'movable',sum(bool(shifts(r)) for r in roles))

def triples(U):
    return [(x,y-x) for x in U for y in U if y>x and 2*y-x in U]
def check(n):
    tested=0
    for mask in range(1<<n):
        if mask.bit_count()<3:continue
        U={i for i in range(n) if mask>>i&1}
        E=triples(U)
        if not E: continue
        by=Counter(a for x,a in E)
        P=set(by)
        D={x:set() for x in U}
        for x,a in E:
            for i in range(3):D[x+i*a].update([a,-a])
        for c in P:
            covered={}
            for x,a in sorted(E):
                if a==c and all(x+i*c not in covered for i in range(3)):
                    covered.update({x+i*c:i for i in range(3)})
            for x,a in E:
                r=tuple(covered.get(x+i*a,3) for i in range(3))
                for v in shifts(r):
                    b=a+c*(v[1]-v[0])
                    if b==0:
                        assert a in (c,2*c)
                        continue
                    pts=[x+i*a+c*v[i] for i in range(3)]
                    assert all(y in U for y in pts) and pts[2]-pts[1]==pts[1]-pts[0]==b
                    assert any(a in D[x+i*a] and b in D[x+i*a] for i in range(3) if v[i]==0)
                    tested+=1
        four=sum(x+3*a in U for x,a in E)
        assert four<=sum(by.values())
    return tested
print('integer moves',check(14))

from math import lcm
def tensor(d):
    B=13**d
    L=lcm(*range(1,d+3))
    W=10*L
    R=[0,1,3]
    a=(0,2,6)
    pack=lambda v:sum(x*13**i for i,x in enumerate(v))
    U={W*(j*B+pack(v))+r for j,F in enumerate((a,(1,3,4),a)) for v in product(F,repeat=d) for r in R}
    edges=set()
    for sign in product((-1,1),repeat=d):
        sites=set()
        for word in product(range(3),repeat=d):
            x=pack([a[i] for i in word])
            y=pack([a[(i+s)%3] for i,s in zip(word,sign)])
            for r in R:
                start=W*x+r
                step=W*B+W*(y-x)//2
                assert step%L==0 and (start,step) not in edges
                edges.add((start,step))
                sites.update(start+i*step for i in range(3))
        assert sites==U and len(U)==3**(d+1)*len(R)
    assert set(triples(U))==edges
    assert not any(x+3*b in U for x,b in edges)
    assert Counter(Counter(b for x,b in edges).values())=={len(R):6**d}
    print('tensor', d,len(U),len(edges),len(set(b for x,b in edges)))
for d in range(1,6): tensor(d)
