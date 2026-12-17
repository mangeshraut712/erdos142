"""Exact checks of the short residue projection and the two grid bounds."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from random import Random
import json

checks=Counter()


def aps(A,k):
    for x,y in combinations(sorted(A),2):
        w=tuple(x+i*(y-x) for i in range(k))
        if all(v in A for v in w):yield w


def check_image(B,N,d,u,P,Q,a,b):
    # lambda=P/Q, w=a/b. Translate on the exact denominator Q*b.
    assert gcd(u,d)==1 and a*P<=Q*b
    L=Q*b
    width=a*P*d
    gaps=sum(min([a]+[b*((x-y)//d) for y in B if x>y and (x-y)%d==0]) for x in B)
    total=0
    for shift in range(L*d):
        Y={}
        for x in B:
            lo=P*b*x+shift
            y=(lo+((u*x*L-lo)%(L*d)))//L
            assert y*L>=lo and (y-u*x)%d==0
            if y*L<lo+width: Y.setdefault(y,[]).append(x)
        if Y:
            assert min(Y)*L>=shift and max(Y)*L<shift+N*P*b+width
        total+=len(Y)
        checks['image translations']+=1
        for k in (3,4,5):
            for edge in aps(Y,k):
                src=[Y[x][0] for x in edge]
                assert len(set(src))==k
                for i in range(k-2):
                    assert (src[i]-2*src[i+1]+src[i+2])%d==0
                res=[P*b*x-y*L for x,y in zip(src,edge)]
                assert max(res)-min(res)<a*P*d
                if k==3 and a==3 and b==2:
                    assert abs(src[0]-2*src[1]+src[2]) in (0,d,2*d)
                checks['lifted progressions']+=1
    assert total==P*d*gaps
    checks['exact occupancy sums']+=1
    if not list(aps(B,3)) and a==3 and b==2:
        assert 2*gaps>=5*len(B)
        checks['free gaps']+=1


def grid(r,q,A,B,delta):
    # Uniform lambda on [(1−delta)A/B,A/B], scaled rational source r/q,
    # and width w=3/2, using rational endpoint lengths in lambda.
    assert gcd(q,r)==1
    hi=F(A,B)
    lo=hi*(1-delta)
    allowed=0
    n=0
    phi=sum(gcd(q,t)==1 for t in range(q))
    left=r*lo-q*hi*F(3,2)
    right=r*hi+q*hi*F(3,2)
    for i in range(left.numerator//left.denominator,2+right.numerator//right.denominator):
        if not i or not left<=i<=right:continue
        n+=1
        if gcd(i,q)!=1:continue
        iv=min(hi,F(2*i,2*r-3*q)) if 2*r>3*q else hi
        jv=max(lo,F(2*i,2*r+3*q))
        if 2*r<3*q:
            jv=max(jv,F(2*i,2*r-3*q))
        elif 2*r==3*q and i<=0:continue
        allowed+=max(0,iv-jv)
    if n:
        assert 1<=hi*(r+F(3*q,2))
        assert n<=hi*((1+delta)*r+F(9*q,2))
    assert allowed<=n*min(hi-lo,3*hi*q/r)
    prob=allowed/(phi*(hi-lo))
    assert prob<=12*hi*q/(delta*phi)
    checks['grid integrals']+=1
    if n and q*hi<1:checks['motion cases']+=1
    if n and q*hi>=1:checks['wide grid cases']+=1


def run():
    seed=Random(154)
    for d in range(1,11):
        for i in range(25):
            N=seed.randint(7,25)
            B={x for x in range(N) if seed.randrange(3)}
            if i%3==0:
                for x,y,z in list(aps(B,3)): B.discard(y)
            u=seed.choice([u for u in range(1,d+1) if gcd(u,d)==1])
            for P,Q,a,b in [(1,2,3,2),(2,7,3,2),(3,5,3,2),(1,4,5,2)]:
                check_image(B,N,d,u,P,Q,a,b)
    for q in range(1,61):
        for r in range(1,120):
            if gcd(q,r)!=1:continue
            for delta,den in [(F(1,3),3),(F(1,8),13),(F(1,2),37)]:
                grid(r,q,1,den,delta)
    print(json.dumps(dict(checks),sort_keys=True,indent=2))


if __name__=='__main__': run()
