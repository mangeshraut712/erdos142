#!/usr/bin/env python3
"""Finite checks for the identities and couplings of (S25)--(S38)."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, prod
import json


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def moments(x):
    return (sum(x),dot(x,x))


def translated(x,v,j):
    return tuple(a+j*b for a,b in zip(x,v))


def normalize(w):
    total=sum(w.values())
    assert total>0
    return {x:t/total for x,t in w.items() if t}


def check_bounded(out):
    # All pairs of step permutations, with both single and joint degrees.
    m=7
    coeff=(-1,0,0,1)
    steps=list(set(permutations(coeff)))
    n=len(coeff)
    delta=dot(coeff,coeff)
    for j in (-1,0,1):
        counts=Counter()
        joint=Counter()
        words=[y for y in product(range(m),repeat=n)
               if moments(y)==(12,40+j*j*delta)]
        assert words
        degree=Counter()
        for y in words:
            viable=[v for v in steps if dot(v,y)==j*delta]
            counts.update(viable)
            joint.update(product(viable,repeat=2))
            degree[y]=F(len(viable),len(steps))
        assert sum(degree.values())==F(sum(counts.values()),len(steps))
        assert sum(t*t for t in degree.values())==F(sum(joint.values()),len(steps)**2)
        assert sum(degree.values())>0
        parallel=0
        for v,w in product(steps,repeat=2):
            rank_two=False
            for i,k in product(range(n),repeat=2):
                if v[i]*w[k]!=w[i]*v[k]:
                    rank_two=True
            for x,z in zip(v,w):
                translated_rank=any((v[i]-x)*(w[k]-z)!=(w[i]-z)*(v[k]-x)
                                    for i,k in product(range(n),repeat=2))
                assert translated_rank==rank_two
            parallel+=int(not rank_two)
            out["affine_rank_pairs"]+=1
        assert parallel==2*len(steps)
        out["degree_formulas"]+=2


def poly_mul(a,b):
    c=[F()]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for k,y in enumerate(b):
            c[i+k]+=x*y
    return c


def integrate(a):
    return sum(F(x,i+1) for i,x in enumerate(a))


def check_variance(out):
    # The uniform continuum law has L=180(t^2-t+1/6).
    z=[F(1,2),F(1,3)]
    C=[[F(1,i+k+3)-z[i]*z[k] for k in range(2)] for i in range(2)]
    assert [dot(row,(-180,180)) for row in C]==[0,1]
    L=[30,-180,180]
    assert [integrate([0]*k+L) for k in range(3)]==[0,0,1]
    a=[0,0,30,-60,30]
    assert [(i+1)*(i+2)*a[i+2] for i in range(3)]==[2*t for t in L]
    assert sum(a)==0 and sum(i*t for i,t in enumerate(a))==0
    assert a==poly_mul([0,30,-30],[0,1,-1])
    assert integrate(a)==1
    c01=integrate([0]+a)
    c11=integrate([0,0]+a)
    assert c11>c01*c01 and integrate(poly_mul(a,a))>1
    # Mixing a copy dilated by B with mass 1/B increases the normalized
    # fourth moment without changing the normalized variance.
    prev=F()
    for B in range(2,101):
        var=1-F(1,B)+B
        moment4=(1-F(1,B)+B**3)/var**2
        assert moment4>prev
        prev=moment4
        out["fourth_moment_mixtures"]+=1
    assert prev>90
    out["variance_polynomial_checks"]+=1


def primitive(w):
    # Integral from 0 of the compactly supported (1-w^2)^6 on [-1,1].
    return sum((-1)**k*comb(6,k)*w**(2*k+1)/(2*k+1) for k in range(7))


def rounding(x,m):
    # Rational multiple of the scale t(1-t). The factor is chosen to
    # give nonzero finite steps, including absolute value two.
    scale=F(9*x*(m-x),20*m)
    if not scale:
        return {0:F(1)}
    law={}
    for v in range(-m,m+1):
        lo=max(F(-1),(v-F(1,2))/scale)
        hi=min(F(1),(v+F(1,2))/scale)
        if lo<hi:
            law[v]=(primitive(hi)-primitive(lo))/(2*primitive(F(1)))
    assert sum(law.values())==1
    assert all(w>0 and law[-v]==w and 0<=x+v<m and 0<=x-v<m for v,w in law.items())
    return law


def check_rounding(out):
    m=15
    p=normalize({i:F(3,2)**i for i in range(m)})
    K=[rounding(x,m) for x in range(m)]
    assert max(max(q) for q in K)>=2
    means=[sum(p[x]*x**k for x in p) for k in (1,2)]
    V2=sum(p[x]*q*v*v for x in p for v,q in K[x].items())
    assert V2>0
    prior={}
    post={}
    for j in (-1,0,1):
        joint=[Counter() for y in range(m)]
        for x in p:
            for v,t in K[x].items():
                joint[x+j*v][v]+=p[x]*t
        prior[j]=[sum(a.values()) for a in joint]
        post[j]=[normalize(a) for a in joint]
        assert sum(prior[j])==1 and min(prior[j])>0
        assert dot(prior[j],range(m))==means[0]
        assert dot(prior[j],[i*i for i in range(m)])==means[1]+j*j*V2
        vals=[F(),F(),F()]
        for y,a in enumerate(joint):
            for v,t in a.items():
                assert prior[j][y]*post[j][y][v]==t
                for l,w in enumerate((v,v*v,y*v)):
                    vals[l]+=t*w
                out["posterior_digit_atoms"]+=1
        assert vals==[0,V2,j*V2]
    for base,delta in [((6,6,6,10),2),((6,6,10,10),4),((7,7,7,9),6)]:
        n=len(base)
        s,u=moments(base)
        steps=[v for v in product(range(-2,3),repeat=n) if moments(v)==(0,delta)]
        assert steps
        outputs={j:Counter() for j in prior}
        for x in product(range(m),repeat=n):
            if moments(x)!=(s,u):
                continue
            for v in steps:
                if dot(x,v):
                    continue
                mass=prod(p[a]*K[a].get(b,0) for a,b in zip(x,v))
                if mass:
                    for j in prior:
                        y=translated(x,v,j)
                        assert dot(y,v)==j*delta and moments(y)==(s,u+j*j*delta)
                        outputs[j][y]+=mass
                    out["admissible_step_pairs"]+=1
        assert all(outputs.values())
        for j in prior:
            model=Counter()
            uncond=Counter()
            for y in product(range(m),repeat=n):
                if moments(y)!=(s,u+j*j*delta):
                    continue
                uncond[y]=prod(prior[j][a] for a in y)
                acceptance=sum(prod(post[j][a].get(b,0) for a,b in zip(y,v))
                               for v in steps if dot(y,v)==j*delta)
                if acceptance:
                    model[y]=uncond[y]*acceptance
            assert model==outputs[j]
            # The squared density identity used after (S31) is exact
            # for any exponential reference, including the uniform one.
            D=m*dot(prior[j],prior[j])
            q=[m*t*t/D for t in prior[j]]
            Pq=sum(prod(q[a] for a in y) for y in uncond)
            chi=len(uncond)*sum(t*t for t in normalize(uncond).values())
            assert D**n*Pq*F(len(uncond),m**n)/sum(uncond.values())**2==chi
            assert chi>=1
            out["full_posterior_identities"]+=1


def dist_num(k,m):
    return min(k%m,(-k)%m)


def check_frequencies(out):
    # Test spacing away from the rational intervals in (S36).
    for m,K in product((53,97,157),(2,3,4)):
        M=3*m
        for i in range(M):
            if any(dist_num(q*i,M)*m<=q*K*M for q in range(1,K+1)):
                continue
            small=[h for h in range(1,47) if 2*m*dist_num(h*i,M)<=K*M]
            assert all(y-x>=K for x,y in zip(small,small[1:]))
            out["minor_frequency_checks"]+=1
    # Lattice parity and the volume factor at two separated digits.
    for v,y in product(range(-20,21),range(32)):
        assert (v+v*v)%2==0
        out["parity_checks"]+=1
    for m in (17,23):
        for y,z in product(range(m),repeat=2):
            if y>=z:
                continue
            K=3
            images=Counter(((a+y*w)%m,(a+z*w)%m) for a,w in product(range(m),range(-K,K+1)))
            assert max(images.values())==1
            assert z-y>0
            out["frequency_maps"]+=1


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    out=Counter()
    check_bounded(out)
    check_variance(out)
    check_rounding(out)
    check_frequencies(out)
    print(json.dumps(out,sort_keys=True))
