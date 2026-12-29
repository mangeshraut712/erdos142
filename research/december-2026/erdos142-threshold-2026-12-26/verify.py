from fractions import Fraction as F
from functools import lru_cache
from collections import Counter
from itertools import combinations
from math import inf
C=Counter()
@lru_cache(None)
def profile(n,k,q):
    E=[sum(1<<(a+i*d) for i in range(k)) for d in range(q,n,q) for a in range(n-(k-1)*d)]
    g=[inf]*(n+1)
    for x in range(1<<n):
        m=x.bit_count()
        g[m]=min(g[m],sum(x&f==f for f in E))
    return tuple(g)
def convolution(n,k,q):
    g=[0]
    for i in range(q):
        row=profile(len(range(i,n,q)),k,1)
        new=[inf]*(len(g)+len(row)-1)
        for j,a in enumerate(g):
            for h,b in enumerate(row):
                new[j+h]=min(new[j+h],a+b)
        g=new
    return tuple(g)
def score(g,x):return max(j-e*x for j,e in enumerate(g))
def rank(g):return max(i for i,e in enumerate(g) if not e)
def inverse(g,z):return max((j-z)/e for j,e in enumerate(g) if e)
@lru_cache(None)
def breaks(g):
    out=set()
    for i,j in combinations(range(len(g)),2):
        if g[j]==g[i]: continue
        x=F(j-i,g[j]-g[i])
        if x>0 and score(g,x)==i-x*g[i]:out.add(x)
    return out
def theta(g,h,margin,end):
    R=rank(h)
    if end<=R:return F(0),None
    A={F(R),end}
    A.update(score(g,x)-margin for x in breaks(g))
    A.update(score(h,x) for x in breaks(h))
    return max((inverse(g,z+margin)/inverse(h,z),z) for z in A if R<=z<=end)
def actual(g,h,H,t):
    points={F(1),1/H}|breaks(g)|{x/t for x in breaks(h)}
    return max((score(g,x)-score(h,t*x),1/x) for x in points if 1/H<=x<=1)
examples={}
for k in range(3,6):
 for n in range(k,16):
    g=profile(n,k,1)
    for q in range(2,n+1):
        h=profile(n,k,q)
        assert h==convolution(n,k,q)
        C['profiles']+=1
        for H in [F(2),F(5),F(12),F(64),F(2**k*(2*n-1).bit_length()**(4*(k-1)))]:
            full=score(g,1/H)
            delta=full-rank(g)
            if delta<=0:continue
            low=1/H
            knots=sorted({low,F(1)}|{x for x in breaks(g) if low<x<1})
            budget=F(0)
            for x1,x2 in zip(knots,knots[1:]):
                mid=(x1+x2)/2
                act=[(j,e) for j,e in enumerate(g) if j-e*mid==score(g,mid)]
                assert len(act)==1
                j,e=act[0]
                budget+=(x2-x1)*h[j]
            previous=F(0)
            accumulated=F(0)
            for eta in [F(1,10),F(1,2),F(3,4)]:
                margin=delta*eta
                z=full-margin
                a,y=theta(g,h,margin,z)
                assert 0<=a<=1
                C['thresholds']+=1
                accumulated+=(eta-previous)*a*delta
                previous=eta
                if z>rank(h):
                    assert a>=(z/rank(h))**(k-1)/H
                    C['sampling']+=1
                if a:
                    assert actual(g,h,H,1/a)[0]==margin
                    C['boundary']+=1
                for t in {F(1),F(2),F(4),F(10),H}|({F(99,100)/a,F(101,100)/a} if a else set()):
                    if t<1: continue
                    d,v=actual(g,h,H,t)
                    assert (d>margin)==(t*a>1)
                    C['checks']+=1
                    if d>margin:
                        C['hits']+=1
                        if t==int(t) and score(g,1/H)-score(h,t/H)<=margin and q==2 and H<=64:
                            examples.setdefault('interior',(n,k,q,H,t,eta,rank(g),full,rank(h),d,v,a,y,g,h))
                        if H>64 and t==2 and q==2:
                            examples.setdefault('original',(n,k,q,H,t,eta,rank(g),full,rank(h),d,v,a,y,g,h))
                if a==0 and q==2 and n>=2*k:
                    examples.setdefault('none',(n,k,q,H,eta,rank(g),full,rank(h)))
            assert accumulated<=budget
            C['integral lower tests']+=1
g,h=profile(5,3,1),profile(5,3,2)
H=F(8*4**8)
d=score(g,1/H)-4
assert actual(g,h,H,F(10))==(F(3,5),F(10))
assert d/2>6/H and F(3,5)>d/2
assert theta(g,h,d/2,score(g,1/H)-d/2)[0]==(1-d/2)/4
print(C)
for key,val in examples.items(): print(key,val)
for k in (3,4,5):
    for n in range(k,16):
        for H in (F(2),F(5),F(12),F(64),F(2**k*(2*n-1).bit_length()**(4*(k-1)))):
            U=score(profile(n,k,1),1/H)
            r=rank(profile(n,k,1))
            for weights in ({q:1 for q in range(2,n+1)}, {q:q for q in range(2,n+1)}, {q:1 for q in range(2,n+1) if all(q%i for i in range(2,q))}):
                b=max(sum(w for q,w in weights.items() if d%q==0) for d in range(1,(n-1)//(k-1)+1))
                lhs=F(0)
                for q,w in weights.items():
                    R=rank(profile(n,k,q))
                    lhs+=w*max(0,U**k-R**k)/(k*H*R**(k-1))
                assert lhs<=b*(U-r)
                C['rank budget tests']+=1
                if lhs>0:C['positive rank budgets']+=1
print(C)
print('N=5 notebook price test: H=524288, v=10, gap=3/5, exact threshold check passed')
