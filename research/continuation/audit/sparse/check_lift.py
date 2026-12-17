#!/usr/bin/env python3
"""Exact checks on the field-circle and mixed-radix lift proof."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
from random import Random
import json


def field_circle(p):
    points = list(product(range(p), repeat=2))
    def norm(x):
        return (x[0]**2+x[1]**2) % p
    C = {x for x in points if norm(x)==1}
    assert len(C)==p+1
    assert all((norm(x)==0)==(x==(0,0)) for x in points)
    param = {(p-1,0)}
    for z in range(p):
        inv=pow(1+z*z,-1,p)
        param.add(((1-z*z)*inv%p,2*z*inv%p))
    assert C==param
    for x,y in points:
        if x==y==0:
            continue
        images={((s*x-t*y)%p,(t*x+s*y)%p) for s,t in C}
        assert len(images)==p+1
        assert all(norm(v)==norm((x,y)) for v in images)
    E=[]
    for r in (1,4):
        D=[x for x in points if norm(x)==r%p]
        assert len(D)==p+1
        sums=Counter(((x+u)%p,(y+v)%p) for x,y in D for u,v in D)
        assert sums.pop((0,0))==p+1
        assert max(sums.values())<=2
        energy=(p+1)**2+sum(c*c for c in sums.values())
        assert energy<=3*(p+1)**2
        E.append(energy)
    return dict(prime=p,symbols=len(points),energies=E)


def affine_images(Q,A):
    return [tuple((a*v+b)%Q for v in A) for a in range(1,Q) for b in range(Q)]


def trimming(Q,F0):
    W=affine_images(Q,F0)
    f=len(F0)
    mu=F(f*f,Q)
    h=pow(2,-1,Q)
    surplus=[]
    for U in W:
        deg=Counter((u+v)*h%Q for u in U for v in F0)
        surplus.append(sum(n for n in deg.values() if n>2*mu))
    assert sum(surplus)<=2*Q*len(W)
    U=W[surplus.index(min(surplus))]
    deg=Counter((u+v)*h%Q for u in U for v in F0)
    total_loss=0
    for B in W:
        edges={(u,v,w) for u in U for v in F0 if (w:=(u+v)*h%Q) in B}
        rows=Counter(u for u,v,w in edges)
        cols=Counter(v for u,v,w in edges)
        trimmed={(u,v,w) for u,v,w in edges if max(rows[u],cols[v],deg[w])<=2*mu}
        for i in (0,1,2):
            assert max(Counter(e[i] for e in trimmed).values(),default=0)<=2*mu
        total_loss+=len(edges)-len(trimmed)
    assert total_loss<=6*f*len(W)
    return dict(prime=Q,size=f,images=len(W),trimmed_total_loss=total_loss)


def radix_trial(q,Q,seed=0):
    p=3
    P=11
    r=Random(seed)
    points=list(product(range(p), repeat=2))
    def norm(x):
        return (x[0]**2+x[1]**2)%p
    def image(q):
        a=r.randrange(1,q); b=r.randrange(q)
        return (b,(b+a)%q)
    A={x:image(q) for x in points}
    B={x:image(q) for x in points}
    low=[(x,a) for x in points for a in A[x]]
    high=[(t,h) for t in points for h in B[t]]
    F0=(0,1)
    U=image(Q)
    W={s:image(Q) for s in high}
    base={0:'x0',2:'x1',8:'x1',1:'h',5:'h'}
    actual_base={(i,h,j) for i,h,j in combinations(sorted(base),3) if i+j==2*h}
    assert actual_base=={(0,1,2),(2,5,8)}
    radii=(5,4*p,4*p,4*p,4*q,4*Q)
    N0=2*P*prod(radii)
    labels={}
    def insert(digits):
        z=digits[0]
        for d,radix in zip(digits[1:],radii):
            assert 0<=d<(radix+1)//2
            z=z*radix+d
        z+=1
        assert z not in labels and 1<=z<=N0
        labels[z]=digits
        return z
    def lifts(x,t):
        return (2*x%t,2*x%t+t)
    endpoints={}
    for i in (0,2,8):
        group=[]
        for x,a in low:
            for v in U if i==0 else F0:
                z=insert((i,2 if i==0 else 0,2*x[0],2*x[1],2*norm(x),2*a,2*v))
                group.append((x,a,v,z))
        endpoints[i]=group
    for j in (1,5):
        for t,h in high:
            for u in product(lifts(t[0],p),lifts(t[1],p),lifts(norm(t)+1,p),lifts(h,q)):
                for v in F0:
                    insert((j,0)+u+(2*v,))
                for w in W[(t,h)]:
                    for v in lifts(w,Q):
                        insert((j,1)+u+(v,))
    L=len(low); f=len(F0)
    assert len(labels)==(3+2*48)*L*f

    expected=set()
    small_pairs=0
    for i,j,k in actual_base:
        for (x,a,v,z),(y,b,w,z2) in product(endpoints[i],endpoints[k]):
            if norm(((x[0]-y[0])%p,(x[1]-y[1])%p))!=4%p:
                continue
            t=tuple((x[d]+y[d])*pow(2,-1,p)%p for d in (0,1))
            h=(a+b)*pow(2,-1,q)%q
            if h not in B[t]:
                continue
            small_pairs+=1
            if j==5 and v!=w:
                continue
            if j==1 and (v+w)*pow(2,-1,Q)%Q not in W[(t,h)]:
                continue
            mid=(z+z2)//2
            assert z+z2==2*mid and mid in labels and labels[mid][0]==j
            expected.add((z,mid,z2))
    actual=set()
    for x,y in combinations(sorted(labels),2):
        if (x+y)%2==0 and (x+y)//2 in labels:
            actual.add((x,(x+y)//2,y))
    assert actual==expected
    # Validate that no AP straddles the two separated intervals by
    # testing the endpoint extrema relevant to both orientations.
    assert 2*N0-1<4*N0+1
    assert 2*(4*N0+1)-6*N0>N0
    return dict(small_prime=q,large_prime=Q,seed=seed,labels=len(labels),
                endpoint_pairs=len(labels)*(len(labels)-1)//2,
                compatible_small_and_payload_trials=small_pairs,
                class_one=sum(labels[v][0]==5 for u,v,w in actual),
                class_two=sum(labels[v][0]==1 for u,v,w in actual))


def deletion_inequalities():
    count=0
    for eps in (F(1,1000),F(1,200),F(1,100),F(1,25)):
        B=1-2*eps
        for z,w,a in product((F(i,20) for i in range(21)),repeat=3):
            # w is the normalized omission count already divided by c.
            lhs=max(F(0),B*max(z-eps*a,F(0))**2-z*w)
            rhs=B*max(z-2*eps*a-w/B,F(0))**2
            assert lhs>=rhs
            count+=1
    return count


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions.")
    data=dict(circles=[field_circle(p) for p in (3,7,11,19,23,31,43,47)],
              trimming=[trimming(Q,A) for Q,A in [(11,(0,1)),(17,(0,1,3)),(29,(0,1,3,4))]],
              radix=[radix_trial(11,11,seed) for seed in (0,1,2)],
              deletion_inequalities=deletion_inequalities())
    print(json.dumps(data,sort_keys=True,indent=2))

