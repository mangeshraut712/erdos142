#!/usr/bin/env python3
"""Independent finite checks of the higher-order arithmetic sharpness proof."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
from random import Random
import json
import check_obstruction


def template_checks(data):
    for h in range(3,25):
        P=10007
        for I in (set(range(h+1))-{1},set(range(h+1))):
            images=[]
            for x,y in product(I,repeat=2):
                if x==y: continue
                d=(y-x)*pow(h,-1,P)%P
                if {(x+d*i)%P for i in I}==I:
                    images.append((x,y))
                data["affine_permutations_tested"]+=1
            assert sorted(images)==([(0,h),(h,0)] if 1 in I else [(0,h)])
        R=4*h*h
        for a in (2,3):
            w=h*(a-1)
            assert R>(h-1)*w
            assert h*a-w==h
            assert h*(a-1)-(w-1)==1
            assert h*(a-2)-(w-2)==2-h
            for old_1 in range(h+1):
                for old_2 in (range(h+1) if a==3 else [0]):
                    if old_1+old_2<2: continue
                    # Independent calculation of dimension remaining given
                    # the first old slots of each arm, for every count.
                    rows=[]
                    for j,size in enumerate((old_1,old_2)):
                        for s in (list(range(h+1))[:size] if size<2 else [0,h]+list(range(2,size))):
                            rows.append({0:1,j+1:s-1})
                    q=check_obstruction.rank(rows)
                    assert h*(a-q)-(w-old_1-old_2)<=0
                    data["linked_exposure_dimension_checks"]+=1


def support_checks(data):
    for h in range(3,16):
        I=set(range(h+1))-{1}
        P=10007
        for r,s in combinations(sorted(I),2):
            frac={i:(i-r)*pow(s-r,-1,P)%P for i in range(h+1)}
            assert len(set(frac.values()))==h+1
            assert frac[r]==0 and frac[s]==1 and frac[1] not in (0,1)
            # In the generic trace, an alternative template through this
            # symbolic target must use the same supporting pair. Enumerate
            # possible steps there using its position zero.
            known={frac[i] for i in I}
            solutions=[]
            for x in known:
                d=(frac[1]-x)%P
                if {(x+i*d)%P for i in I}==known:
                    solutions.append(d)
            assert solutions==[(frac[1]-frac[0])%P]
            data["generic_template_support_checks"]+=1
        for r in sorted(I):
            coeff={i:(i-1)*pow(r-1,-1,P)%P for i in range(h+1)}
            assert len(set(coeff.values()))==h+1
            assert coeff[1]==0 and coeff[r]==1
            data["generic_incidence_support_checks"]+=1


def ap_witnesses(labels,h):
    x=set(labels)
    return sorted((a,b-a) for a,b in combinations(sorted(x),2)
                  if all(a+j*(b-a) in x for j in range(2,h+1)))


def base_checks(data):
    for h in range(3,13):
        P=10007
        d=h+2
        raw=list(range(h+1))+[h+s*d for s in range(1,h+1)]
        assert ap_witnesses(raw,h)==[(0,1),(h,d)]
        lows={0,h,(d+1)*h}
        integer=[h*i for i in lows]
        for x in raw:
            if x in lows:
                continue
            integer.extend((h*x)%P+i*P for i in range(h))
        assert len(set(integer))==len(integer)
        actual=ap_witnesses(integer,h)
        assert actual==[(0,h),(h*h,h*d)],(h,actual)
        data["integer_base_progressions"]+=len(actual)
        data["integer_base_labels"]+=len(integer)


def small_lift(h,p,q,Q,seed):
    rng=Random(seed)
    assert min(p,q,Q)>h and p%4==3
    def norm(x):
        return sum(u*u for u in x)%p
    def affine(S,t):
        a,b=rng.randrange(1,t),rng.randrange(t)
        return {(a*x+b)%t for x in S}
    def ints(a,b,t):
        return [(a+(b-a)*i*pow(h,-1,t))%t for i in range(h+1)]
    def inter(u,v,i):
        return tuple((h-i)*x+i*y for x,y in zip(u,v))
    def encode(digits):
        sizes=(2*h+1,2*h*p,2*h*p,2*h*p,2*h*q,2*h*Q)
        value=digits[0]
        for x,t in zip(digits[1:],sizes):
            assert 0<=x<(t+1)//2
            value=value*t+x
        return value+1
    points=list(product(range(p),repeat=2))
    A0=set(range(h))
    AA={x:affine(A0,q) for x in points}
    BB={(s,x):affine(A0,q) for s in range(1,h) for x in points}
    F0=set(range(h))
    U=affine(F0,Q)
    W={(s,x,a):affine(F0,Q) for (s,x),group in BB.items() for a in group}
    small=[(x,a) for x in points for a in AA[x]]
    assert len(small)==p*p*h
    expected=0
    marked={1:0,2:0}
    field_edges=0
    count_interpolation=0
    for (x,a),(y,b) in product(small,repeat=2):
        delta=((x[0]-y[0])%p,(x[1]-y[1])%p)
        if norm(delta)!=h*h%p: continue
        field_edges+=1
        pos=list(zip(ints(x[0],y[0],p),ints(x[1],y[1],p)))
        inner=ints(a,b,q)
        assert all(((h-s)*norm(x)+s*norm(y)-h*(norm(pos[s])+s*(h-s)))%p==0 for s in range(h+1))
        if not all(inner[s] in BB[s,pos[s]] for s in range(1,h)):
            continue
        expected+=1
        for kind in (1,2):
            for u,v in product(F0 if kind==1 else U,F0):
                payload=ints(u,v,Q)
                if kind==1 and v!=u:
                    continue
                if kind==2 and not all(payload[s] in W[s,pos[s],inner[s]] for s in range(1,h)):
                    continue
                start,stride=(h,h+2) if kind==1 else (0,1)
                first=(start,0 if kind==1 else 1,*x,norm(x),a,u)
                last=(start+stride*h,0,*y,norm(y),b,v)
                encoded=[]
                for s in range(h+1):
                    digits=inter(first,last,s)
                    if 0<s<h:
                        assert digits[1]==(0 if kind==1 else h-s)
                        theory=(*pos[s],norm(pos[s])+s*(h-s),inner[s],payload[s])
                        for val,z,t in zip(digits[2:],theory,(p,p,p,q,Q)):
                            assert val in {(h*z)%t+i*t for i in range(h)}
                            count_interpolation+=1
                    encoded.append(encode(digits))
                assert all(encoded[i+2]+encoded[i]==2*encoded[i+1] for i in range(h-1))
                marked[kind]+=1
    assert field_edges==len(points)*(p+1)*len(A0)**2
    assert marked[1]>0
    return dict(k=h+1,seed=seed,field_pairs=field_edges,small_tuples=expected,
                class_one=marked[1],class_two=marked[2],checked_lift_digits=count_interpolation)


def sequential_trim(data):
    Q=7
    X={0,1,2}
    aff=[{(a*x+b)%Q for x in X} for a in range(1,Q) for b in range(Q)]
    for h in (3,4,5,6):
        for s in range(1,h):
            for x in range(Q):
                symbols=[[((h-j)*u+j*v)*pow(h,-1,Q)%Q for j in range(h+1)]
                         for v in X for u in range(Q) if ((h-s)*u+s*v)%Q==h*x%Q]
                assert len(symbols)==len(X)
                for j in range(h+1):
                    if j==s: continue
                    vals=[seq[j] for seq in symbols]
                    assert len(set(vals))==len(X)
                    counts=[len(set(vals)&Y) for Y in aff]
                    mu=F(len(X)**2,Q)
                    assert F(sum(counts),len(aff))==mu
                    assert F(sum(z*z for z in counts),len(aff))-mu*mu<=mu
                    data["affine_variance_checks"]+=1
            rho=F(len(X),Q)
            for j in range(1,h):
                mu=len(X)*rho**j
                assert mu*rho**(h-1-j)==len(X)*rho**(h-1)
                data["sequential_rescalings"]+=1


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions.")
    data=Counter()
    template_checks(data)
    support_checks(data)
    base_checks(data)
    sequential_trim(data)
    results=[small_lift(h,7,11,13,seed) for h in range(3,7) for seed in range(3)]
    assert any(r['class_two'] for r in results)
    print(json.dumps(dict(checks=dict(data),lifts=results),indent=2,sort_keys=True))

