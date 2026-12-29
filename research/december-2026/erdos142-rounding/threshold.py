"""Check physical threshold repairs and their conditional averages."""
from itertools import combinations,product
from functools import lru_cache
from fractions import Fraction as F
@lru_cache(None)
def tau(rows):
    return 0 if not rows else 1+min(tau(tuple(e for e in rows if x not in e)) for x in rows[0])
def free(A):
    return not any((x+z)%2==0 and (x+z)//2 in A for x,z in combinations(A,2))
def test(A,h):
    pins=set(); odd=[]; even=[]
    for x,z in combinations(A,2):
        for y in A:
            d=x+z-2*y
            i=int(d<0)
            if abs(d)==h:
                pins.add((y,1-i));odd.append(((x,i),(z,i)))
            if abs(d)==2*h:even.append(((x,i),(z,i),(y,1-i)))
    if not odd or not even or len(set(sum(odd,())))!=2*len(odd):return
    O=[e for e in odd if not pins.intersection(e)]
    H=[e for e in even if not pins.intersection(e)]
    for bits in product((0,1),repeat=len(A)-1):
        s=dict(zip(A,(0,)+bits))
        active=lambda e:len({s[x]^i for x,i in e})==1
        U=tuple(e for e in O if active(e))
        R=tuple(e for e in H if active(e))
        def loss(rows):
            return min(tau(tuple(e for e in rows if set(c).isdisjoint(e))) for c in product(*U))
        opt=loss(R)
        assert len(U)+opt==tau(U+R)
        if not R:continue
        def pos(v):return v[0]+h*v[1]
        for e in R:
            assert 2*pos(e[2])==pos(e[0])+pos(e[1])
        total=full=gain=strict=0
        for side in (0,1):
            X=[e for e in R if s[e[0][0]]^e[0][1]==side]
            if not X:continue
            pairs=[u for u in U if any(set(u)&set(e) for e in X)]
            A0=set(sum(pairs,()))
            aopt=loss(X)
            base=sum(F(1,2**len(A0.intersection(e))) for e in X)
            minbound=base
            full+=sum(set(e)<=A0 for e in X)
            for cut in [-1]+sorted(map(pos,A0)):
                avg=F(0)
                for flip in [0,1]:
                    def good(v):return int(pos(v)>cut)^v[1]==flip
                    pool=[tuple(v for v in u if good(v)) for u in pairs]
                    price=pool.count(())
                    b=F(price)
                    for e in X:
                        inside=set(e)&A0
                        if all(good(v) for v in inside):
                            assert len(inside)<3
                            b+=F(1,2**sum(len(w)==2 and bool(set(w)&inside) for w in pool))
                    actual=[]
                    for selected in product(*(w or (None,) for w in pool)):
                        live=[e for e in X if (set(e)&A0)<=set(selected)]
                        actual.append(price+len(live))
                        assert price+tau(tuple(live))>=aopt
                    assert b==F(sum(actual),len(actual))
                    avg+=b/2
                    minbound=min(minbound,b)
                    total+=1
                cross=sum((pos(u[0])>cut)!=(pos(u[1])>cut) for u in pairs)
                assert avg<=F(len(pairs)-cross,2)+sum(F(1,2) if set(e)&A0 else 1 for e in X if not set(e)<=A0)
                if cut==-1:
                    tier=F(len(pairs),2)
                    for e in X:
                        Ue=set(e)&A0
                        if not Ue:tier+=1
                        elif len(Ue)==1:tier+=F(1,4)
                        elif len(Ue)==2 and len({i for x,i in Ue})==1:tier+=F(1,8)
                    assert avg==tier
            outside=[set(e)-A0 for e in X if set(e)-A0]
            covercost=tau(tuple(tuple(sorted(e)) for e in outside))
            overlap=max(sum((pos(u[0])>k)!=(pos(u[1])>k) for u in pairs) for k in [-1]+list(map(pos,A0)))
            assert aopt<=covercost+F(len(pairs)-overlap,2)
            assert aopt<=minbound
            gain+=minbound<base
            strict+=int(minbound)<int(base)
        yield 1,total,full,gain,strict
for h in (5,7,9,11,13):
    counts=[0]*5
    for A in combinations(range(2*h+3),5):
        if A[0] or len({x%h for x in A})!=5 or not free(set(A)):continue
        for row in test(A,h):counts=[x+y for x,y in zip(counts,row)]
    print(h,*counts)
# Plant an active even row with three independent odd endpoint pairs.
from random import Random
rng=Random(142)
h=101
for trial in range(500):
    y=rng.randrange(200,400)
    x=rng.randrange(40,180)
    z=2*y+2*h-x
    a,b,c=rng.sample(range(350,650),3)
    A=sorted([x,y,z,a,b,c,2*a+h-x,2*b+h-z,2*c-h-y])
    if len({v%h for v in A})!=9 or not free(set(A)):continue
    rows=list(test(A,h))
    if sum(r[2] for r in rows):
        print('planted',A,*map(sum,zip(*rows)))
        break
else:raise AssertionError('no three-pair example')
