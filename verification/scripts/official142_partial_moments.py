#!/usr/bin/env python3
"""Finite arithmetic and coupling checks for (S11)--(S24)."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, factorial, isqrt
from random import Random
import json


def square(x):
    return sum(t*t for t in x)


def moments(x):
    return sum(x),square(x)


def four(t):
    for a in range(isqrt(t),-1,-1):
        u=t-a*a
        for b in range(isqrt(u),-1,-1):
            v=u-b*b
            for c in range(isqrt(v),-1,-1):
                d=isqrt(v-c*c)
                if d*d==v-c*c:
                    return (a,b,c,d)
    raise AssertionError(t)


def verify_steps(out):
    rng=Random(142)
    family=list(permutations((1,2,3,4)))
    H=square(family[0])
    assert len(family)==24 and all(square(v)==H for v in family)
    for v,w in product(family,repeat=2):
        if v==w:
            continue
        assert any(v[i]*w[l]!=v[l]*w[i] for i,l in product(range(4),repeat=2))
        out["nonparallel_pairs"]+=1
    m=8192
    for _ in range(200):
        k=rng.randrange(1,6)
        a=rng.randrange(1,101)
        h=k*H*(1+a*a)+rng.randrange(k*H*(2*a+1))
        A=isqrt((h-k*H)//(k*H))
        R,r=divmod(h-k*H*(1+A*A),k)
        assert A==a and 0<=R<H*(2*A+1) and 0<=r<k
        coeff=[]
        for i in (0,1):
            for _ in range(k):
                v=tuple(A**i*t for t in rng.choice(family))+four(R*i)
                sign=rng.choice((-1,1))
                coeff.extend(sign*t for t in v)
        coeff.extend(four(r))
        assert square(coeff)==h
        V=[t for c in coeff for t in (c,-c)]
        assert sum(V)==0 and square(V)==2*h
        assert 4*max(map(abs,V))<m
        X=[t for _ in coeff for t in [rng.randrange(m//4,3*m//4)]*2]
        X[0]+=coeff[1]
        X[2]-=coeff[0]
        assert sum(v*x for v,x in zip(V,X))==0
        for j in (-1,0,1):
            y=[x+j*v for x,v in zip(X,V)]
            assert all(0<=t<m for t in y)
            assert moments(y)==(sum(X),square(X)+j*j*2*h)
        out["norm_and_shift_trials"]+=1


def pair_model():
    # A two-digit slot model. The signed active shift is (v,-v).
    m=5
    alpha=F(1,16)
    q=(0,1,2,1,0)
    P={}
    probs={v:{} for v in (0,-1,1)}
    for x,y in product(range(m),repeat=2):
        a=(x,y)
        P[a]=F(1,m*m)
        Q=F(q[x]*q[y],16)
        probs[0][a]=(P[a]-alpha*Q)/(1-alpha)
        assert alpha*Q<=P[a]/2 and probs[0][a]>0
        probs[-1][a]=probs[1][a]=Q
    assert all(sum(r.values())==1 for r in probs.values())
    return m,alpha,P,probs


def verify_joint(out):
    m,alpha,P,probs=pair_model()
    signs=(0,1,-1)
    activity={0:1-alpha,1:alpha/2,-1:alpha/2}
    allowed=[(v,w) for v,w in product(signs,repeat=2) if (v!=0)+(w!=0)==1]
    assert len(allowed)==4
    degrees={}
    for j in (-1,0,1):
        shifted={v:Counter() for v in signs}
        for v in signs:
            for (x,y),mass in probs[v].items():
                if mass:
                    shifted[v][x+j*v,y-j*v]+=mass
        for v in signs:
            assert set(shifted[v])<=set(P)
            assert sum(shifted[v].values())==1
        # The one-copy output law averaged over unconstrained choices.
        bar={a:sum(activity[v]*shifted[v][a] for v in signs) for a in P}
        z={}
        linear={}
        for v,w in product(signs,repeat=2):
            L=Counter()
            for a in P:
                t=a[0]-a[1]
                L[v*t,w*t]+=shifted[v][a]*shifted[w][a]/P[a]
            z[v,w]=sum(L.values())
            assert z[v,w]>0
            linear[v,w]=L
        single=sum(activity[v]*activity[w]*z[v,w] for v,w in z)
        assert single==1+sum((bar[a]-P[a])**2/P[a] for a in P)
        if j==0:
            assert single==1
        # Conditional normalizer identity for two slots with one active.
        tilt={(v,w):activity[v]*activity[w]*z[v,w]/single for v,w in z}
        assert sum(tilt.values())==1
        both=(2*alpha*(1-alpha))**2
        count_prob=F()
        average=F()
        weighted=F()
        for vs,ws in product(allowed,repeat=2):
            u=(vs[0],ws[0])
            v=(vs[1],ws[1])
            count_prob+=tilt[u]*tilt[v]
            average+=z[u]*z[v]/16
            joint=sum(t*linear[v][2*j-x,2*j-y] for (x,y),t in linear[u].items())
            weighted+=joint/16
        assert single**2*count_prob/both==average
        # Enumerate the one-copy output restricted by X dot V = 0.
        sub=Counter()
        for v,w in allowed:
            for a,b in product(P,repeat=2):
                if v*(a[0]-a[1])+w*(b[0]-b[1]):
                    continue
                val=probs[v][a]*probs[w][b]/4
                if val:
                    sub[a[0]+j*v,a[1]-j*v,b[0]+j*w,b[1]-j*w]+=val
        assert sum(sub.values())==F(3,8)
        assert sum(t*t*m**4 for t in sub.values())==weighted
        degrees[j]=sub
        out["joint_identity_tests"]+=1
    return m,degrees


def verify_completion(m,degrees,out):
    # Three untouched digits. Take a fixed full sum and square sum.
    full=Counter(moments(x) for x in product(range(m),repeat=7))
    suffix=defaultdict(list)
    for x in product(range(m),repeat=3):
        suffix[moments(x)].append(x)
    s,u=14,38
    for j in (-1,0,1):
        U=u+2*j*j
        density=degrees[j]
        viable={x:t for x,t in density.items() if suffix[s-sum(x),U-square(x)]}
        retained=sum(viable.values())
        assert retained>0
        extended=Counter()
        prediction=F()
        for x,t in viable.items():
            options=suffix[s-sum(x),U-square(x)]
            marginal=F(len(options),full[s,U])
            assert marginal==F(1,m**4)*F(len(options),m**3)/F(full[s,U],m**7)
            prediction+=(t/retained)**2/marginal
            for z in options:
                extended[x+z]+=t/retained/len(options)
        assert all(moments(x)==(s,U) for x in extended)
        assert sum(extended.values())==1
        assert sum(t*t for t in extended.values())*full[s,U]==prediction
        assert prediction>=1
        if j==0:
            center=retained
        else:
            endpoint=retained
        out["completion_sites"]+=len(extended)
    assert center==endpoint


def verify_scales(out):
    # One choice for the annular count when m >= 2**d.
    assert sum(F(6**i,factorial(i)) for i in range(12))>256
    assert ((1+F(2,255))/(1-F(6,100)))**2<2
    for d in range(64,10001):
        n=d//64
        D=d-32*n-8
        assert 3*D>=d
        out["dimension_checks"]+=1


def log_bounds(x):
    # Scale to [1,2] and use the explicit series in the text.
    def unit(y):
        assert 1<=y<=2
        z=(y-1)/(y+1)
        low=2*sum(z**j/j for j in range(1,25,2))
        return low, low+2*z**25/(25*(1-z*z))

    x=F(x)
    assert x>0
    power=0
    while x>2:
        x/=2
        power+=1
    while x<1:
        x*=2
        power-=1
    low,high=unit(x)
    shifts=[power*y for y in unit(F(2))]
    return low+min(shifts),high+max(shifts)


def verify_entropy(out):
    lo,hi=F("0.0839706"),F("0.0839707")
    c0,c1=[v/2 for v in log_bounds(2)]
    v=F("21.827")
    Z=1+2/v+2*v**-4/(1-v**-5)
    margin=F(9,10**8)
    assert c0-lo*log_bounds(v)[1]-log_bounds(Z)[1]>margin
    q=[F("0.9160533"),F("0.04196935"),F("0.000004")]
    probs=[q[abs(i)] for i in range(-2,3)]
    assert sum(probs)==1
    assert sum(i*i*q[abs(i)] for i in range(-2,3))==hi
    assert -sum(p*log_bounds(p)[1] for p in probs)-c1>margin
    out["entropy_bracket_checks"]+=2
    # Perturb rational truncated Gaussian laws at fixed norm so that
    # the rounding step is nontrivial, then preserve the exact norm.
    for base,M in product((2,3,5,11,22),(2,3,4)):
        weights=[F(1,base**(j*j)) for j in range(M+1)]
        total=1+2*sum(weights[1:])
        p=[w/total for w in weights]
        t=2*sum(j*j*p[j] for j in range(1,M+1))
        n=10000*t.denominator
        delta=n*t
        assert delta.denominator==1 and delta%2==0
        perturb=F(1,11*n)
        p[0]+=6*perturb
        p[1]-=4*perturb
        p[2]+=perturb
        assert min(p)>0 and p[0]+2*sum(p[1:])==1
        assert 2*sum(j*j*p[j] for j in range(1,M+1))==t
        assert (n*p[2]).denominator>1
        counts=[int(n*prob) for prob in p]
        counts[1]=int(delta)//2-sum(j*j*counts[j] for j in range(2,M+1))
        counts[0]=n-2*sum(counts[1:])
        assert counts[1]>0 and counts[0]>0 and min(counts)>=0
        assert counts[0]+2*sum(counts[1:])==n
        assert 2*sum(j*j*counts[j] for j in range(1,M+1))==delta
        assert max(abs(k-n*y) for k,y in zip(counts,p))<=2*sum(j*j for j in range(2,M+1))
        out["symmetric_rounding_trials"]+=1


def verify_permutations(out):
    for coeff,m in (((-1,0,0,1),5),((-1,-1,1,1),5),((-2,-1,1,2),7)):
        n=len(coeff)
        steps=sorted(set(permutations(coeff)))
        T=len(steps)
        delta=square(coeff)
        M=max(coeff)
        l=coeff.count(1)
        assert sum(coeff)==0 and delta%2==0
        for b in (1,-1):
            overlaps=[sum(v==1 and w==b for v,w in zip(coeff,W)) for W in steps]
            mean=F(l*l,n)
            assert F(sum(overlaps),T)==mean
            assert sum((z-mean)**2 for z in overlaps)/T<=mean
            out["hypergeometric_trials"]+=1
        sums=Counter(sum(x) for x in product(range(m),repeat=n))
        assert sum(sums.values())==m**n
        # The exponential tilt proportional to 2**sum(y) is invariant
        # under these shifts. Count individual outputs before squaring.
        norm=(2**m-1)**n
        transitions={j:Counter() for j in (-1,0,1)}
        for V in steps:
            for x in product(range(M,m-M),repeat=n):
                if sum(v*t for v,t in zip(V,x)):
                    continue
                for j in transitions:
                    y=tuple(t+j*v for t,v in zip(x,V))
                    assert moments(y)==(sum(x),square(x)+j*j*delta)
                    transitions[j][y]+=1
        totals=set()
        for j,actual in transitions.items():
            pair_mass=Counter()
            totals.add(sum(2**sum(y)*k for y,k in actual.items()))
            for y in product(range(m),repeat=n):
                viable=[V for V in steps if sum(v*t for v,t in zip(V,y))==j*delta]
                assert actual[y]<=len(viable)
                for VW in product(viable,repeat=2):
                    pair_mass[VW]+=2**sum(y)
            parallel=0
            for V,W in product(steps,repeat=2):
                rank_two=any(V[i]*W[h]!=V[h]*W[i] for i,h in product(range(n),repeat=2))
                parallel+=int(not rank_two)
                assert (not rank_two)==(V==W or V==tuple(-x for x in W))
                peak=F(2**(m-1),2**m-1)
                assert F(pair_mass[V,W],norm)<=peak**(1+int(rank_two))
                out["rank_pair_checks"]+=1
            assert parallel==2*T
            assert 0<sum(2**sum(y)*k*k for y,k in actual.items())<=sum(pair_mass.values())
        assert len(totals)==1 and min(totals)>0
    for n in range(16,160):
        for l in range(1,n//4):
            T=comb(n,l)*comb(n-l,l)
            U=comb(n,l+1)*comb(n-l-1,l+1)
            assert U*(l+1)**2==T*(n-2*l)*(n-2*l-1)
            assert U*l>T*(l+1)
            out["sparse_ratio_checks"]+=1


def verify_annuli(out):
    # Exhaustively test deletion and residual class occupancy in a cube.
    m,d,b=21,2,21
    words=list(product(range(m),repeat=d))
    levels={x:square(x)-b*sum(x) for x in words}
    full=Counter(moments(x) for x in words)
    assert all(not q%2 for q in levels.values())
    for r in range(3):
        B=2*r
        short=[v for v in product(range(-isqrt(B),isqrt(B)+1),repeat=d) if 0<square(v)<=B]
        marked={x for x in words if any(abs(2*sum(i*j for i,j in zip(x,v))-b*sum(v)+square(v))<=B for v in short)}
        assert len(marked)*m<=(B+1)*len(short)*len(words)
        deleted=Counter(moments(x) for x in marked)
        retained=[x for x in words if x not in marked and 4*deleted[moments(x)]<=full[moments(x)]]
        classes=Counter(moments(x) for x in retained)
        assert retained and all(4*k>=3*full[p] for p,k in classes.items())
        for x,y in product(words,repeat=2):
            if x==y:
                continue
            z=tuple(2*j-i for i,j in zip(x,y))
            if z not in levels:
                continue
            values=[levels[t] for t in (x,y,z)]
            if max(values)-min(values)<=B:
                assert x in marked and z in marked
                out["short_progressions_deleted"]+=1
        out["annulus_models"]+=1


def verify_dimension(out):
    # The Gaussian penalty and the positive critical root. The identity
    # works for any a>0. Parametrize beta by a rational maximizing x.
    for D,d in product(range(12,32),range(5,60)):
        a=F(693,1000)
        L=a*D*D/2
        assert a*d+2*L/d-2*a*D==a*(D-d)**2/d
        out["dimension_identities"]+=1
    c=a/2
    for i in range(1,31):
        x=F(i,10)
        beta=c/(2*a*x)-c*x
        assert c==2*a*x*(beta+c*x)
        assert beta+c*x>0 and beta+2*c*x>0
        assert (2*c*x+beta)**2==beta**2+2*c*c/a
        out["critical_root_trials"]+=1


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    out=Counter()
    verify_steps(out)
    verify_completion(*verify_joint(out),out)
    verify_scales(out)
    verify_entropy(out)
    verify_permutations(out)
    verify_annuli(out)
    verify_dimension(out)
    print(json.dumps(out,sort_keys=True))
