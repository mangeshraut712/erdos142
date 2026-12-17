#!/usr/bin/env python3
"""Exact entropy identities and rational tree normalizers in PAIRED_AUDIT.md."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod
from shannon_check import conv,reverse,entropy_power,den
from predictive_check import normalize
import json

def marginal(Q,fn):
    out=defaultdict(F)
    for x,v in Q.items():
        out[fn(*x)]+=v
    return out

def identities():
    c=Counter()
    for n,s in product(range(2,6),range(16)):
        weights={t:1+(s+sum(a*a*(i+1)+a*s for i,a in enumerate(t)))%5
                 for t in product(range(n),repeat=3)}
        Z=sum(weights.values())
        law={(d,u,v,(d+u+v)%n,(d+u)%n,(d+v)%n):F(w,Z)
             for (d,u,v),w in weights.items()}
        # The arguments are indices of coordinates in (D,U,V,W,D+U,D+V).
        def H(*args):
            return entropy_power(marginal(law,lambda *xs:tuple(xs[i] for i in args)).values(),Z)
        def I(i,j,*zs):
            return H(i,*zs)*H(j,*zs)/(H(*zs)*H(i,j,*zs))
        iwa=I(0,1,3)
        iwb=I(0,4,3)
        assert iwa==I(0,5)/I(0,3)*I(0,1,5)
        assert iwb==I(0,4)/I(0,3)*I(0,2,4)
        M=H(0)*H(1)*H(2)/H(0,1,2)
        assert 1<=I(0,1,5)<=M and 1<=I(0,2,4)<=M
        # Elimination with equality by choosing the exact residual in the premise.
        root=H(0,3)/H(3)
        left=H(0,4)/H(4)
        right=H(0,5)/H(5)
        E=root/(iwa*iwb)**2
        assert (left*right)**2<=root**3*E*M**4
        c['joint_laws']+=1
        c['conditional_identities']+=2
        c['information_bounds']+=2
        c['delta_eliminations']+=1
    return c

def trees():
    c=Counter()
    for n,s,r in product(range(2,6),range(4),range(3)):
        N=2**r
        p=normalize(1+(i*i+s*i+s)%5 for i in range(n))
        q=conv(p,reverse(p))
        # phi = |muhat|^2 has two levels, from mu=theta delta_0+(1-theta) uniform.
        # theta=(1/2)^(4^r) so each fractional power is rational.
        phi=lambda a:F(1,2)**(0 if a%n==0 else 2*4**r)
        factor=lambda h,a:F(1,2)**(0 if a%n==0 else 2*(3**(r-h))*4**h)
        lam=lambda h:F(3,4)**(r-h)
        prior={(i,):x for i,x in enumerate(q)}
        normalizers=[]
        for h in range(r+1):
            if h:
                prior={xs+ys:v*w for xs,v in post.items() for ys,w in post.items()}
            pre=sum(v*phi(sum(xs)) for xs,v in prior.items())
            if h: assert pre>=mean**2
            else: start=pre
            unnorm={xs:v*factor(h,sum(xs)) for xs,v in prior.items()}
            z=sum(unnorm.values())
            post={xs:v/z for xs,v in unnorm.items()}
            mean=sum(v*phi(sum(xs)) for xs,v in post.items())
            assert mean>=pre>0
            assert (z*mean)**lam(h).denominator>=pre**(lam(h).numerator+lam(h).denominator)
            normalizers.append(z)
            c["node_normalizers"]+=1
        Z=prod(z**(N//(2**h)) for h,z in enumerate(normalizers))
        assert Z>=start**(5*N)
        for xs,w in post.items():
            base=prod(q[j] for j in xs)
            fs=prod(factor(h,sum(xs[j:j+2**h])) for h in range(r+1)
                    for j in range(0,N,2**h))
            assert w*Z==base*fs
            c["density_identities"]+=1
        for h in range(r+1):
            k=2**h
            m=marginal(post,lambda *xs:tuple(xs[:k]))
            for j in range(0,N,k):
                assert m==marginal(post,lambda *xs:tuple(xs[j:j+k]))
                c["subtree_marginals"]+=1
        c["tree_laws"]+=1
    return c

def iterate():
    c=Counter()
    for r in range(1,201):
        total=sum(F(3,4)**(h-1)*2**h/F(3,4)**(r-h+1) for h in range(1,r+1))
        assert total<=16*F(3,2)**r
        c["tilt_costs"]+=1
    for j in range(1,1001):
        R=[0]
        for i in range(1,j+1):
            v=R[-1]
            t=min(i*i,j)
            while 4**v < t*3**v:
                v+=1
            assert v==0 or 4**(v-1)<t*3**(v-1)
            R.append(v)
        # sum_i (3/4)^r_i <= sum_i min(i²,j)^(-1) <= 3
        hist=Counter(R[1:])
        assert sum(k*F(3,4)**v for v,k in hist.items())<=3
        c["finite_horizons"]+=1
    return c

if __name__=="__main__":
    print(json.dumps(dict(status="passed",**(identities()+trees()+iterate())),indent=2))
