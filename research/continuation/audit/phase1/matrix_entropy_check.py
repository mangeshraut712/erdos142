#!/usr/bin/env python3
"""Exact arithmetic tests for MATRIX_ENTROPY.tex.

All scalar operations are rational. Logarithms use rational enclosures.
The entropy test on two points concerns a finite analogue. The Gaussian
contraction and the asymptotics in the manuscript remain analytic arguments.
"""
from collections import Counter,defaultdict
from fractions import Fraction as R
from itertools import product
from math import comb
import json
from gaussian_check import dot,eye,tr,add,scale,matmul,quad,inv,vadd
from threshold_check import ln
from heat_check import deriv,energy,smooth,residual,evalpoly,gaussian_moment

def diag(a):
    return [[x if i==j else R(0) for j in range(len(a))] for i,x in enumerate(a)]

def rot(t):
    c=(1-t*t)/(1+t*t); s=2*t/(1+t*t)
    return [[c,-s],[s,c]]

def matrix(a,U):
    return matmul(U,matmul(diag(a),tr(U)))

def linear_operator(A,B):
    # Row-major vec(A Z + Z B).
    n=len(A)
    return [[(A[i][k] if j==l else R(0))+(B[l][j] if i==k else R(0))
             for k,l in product(range(n),repeat=2)]
            for i,j in product(range(n),repeat=2)]

def flat(A):
    return [x for row in A for x in row]

def resolvent(A,B,t):
    return quad(inv(linear_operator(B,scale(t,A))),flat(A))

def fisher(A,V,s):
    return quad(inv(linear_operator(scale(1-s,A),scale(s,A))),flat(V))

def mix(A,B,h=R(3,7)):
    return add(scale(h,A),scale(1-h,B))

def entropy_matrices():
    counts=Counter()
    for seed,l,r in product(range(1,4),(R(0),R(1,3),R(1,4)),(R(2,3),R(-1,4))):
        U=rot(l); W=rot(r)
        assert matmul(tr(U),U)==eye(2) and matmul(tr(W),W)==eye(2)
        a=[R(1,seed+2),1-R(1,seed+2)]
        b=[R(1,seed+4),1-R(1,seed+4)]
        V=[[R(seed+1),R(1,seed+2)],[R(1,seed+2),R(2-seed)]]
        A=matrix(a,U); B=matrix(b,W)
        C=matrix(b,U); D=matrix(a,W)
        assert matmul(A,B)!=matmul(B,A)
        M=matmul(tr(W),U)
        for t in [R(0),R(1,13),R(1),R(81,2)]:
            z=resolvent(A,B,t)
            spectral=sum(a[j]**2*M[i][j]**2/(b[i]+t*a[j])
                     for i,j in product(range(2),repeat=2))
            assert z==spectral
            h=R(seed,seed+3)
            assert resolvent(mix(A,C,h),mix(B,D,h),t)<=h*z+(1-h)*resolvent(C,D,t)
            counts['operator_resolvents']+=1
        for s in [R(0),R(1,7),R(1,2),R(4,5),R(1)]:
            g=fisher(A,V,s)
            X=matmul(tr(U),matmul(V,U))
            assert g==sum(X[i][j]**2/((1-s)*a[i]+s*a[j])
                        for i,j in product(range(2),repeat=2))
            assert fisher(mix(A,B,h),mix(V,C,h),s)<=h*g+(1-h)*fisher(B,C,s)
            counts['fisher_resolvents']+=1
        d=sum(a[j]*M[i][j]**2*ln(a[j]/b[i])[0] for i,j in product(range(2),repeat=2))
        for t in (R(1,10),R(1,6),R(2,5),R(4,5)):
            v=rot(t)[0]; p=quad(A,v); q=quad(B,v)
            pinched=p*ln(p/q)[1]+(1-p)*ln((1-p)/(1-q))[1]
            assert d>=pinched
            assert d>=p*ln(1/q)[1]-ln(R(2))[0]
            counts['pinching_tests']+=1
    return counts

def binary_entropy():
    # Two noncommuting states with fixed diagonal and opposite off-diagonals.
    # x is the oscillation, radius is the spectral contrast.
    def x(z,t):return z*(2*t)/(1-t*t)
    def radius(z,t):return z*(1+t*t)/(1-t*t)
    def pair(z,t):return [((1+z)/2,x(z,t)/2),(x(z,t)/2,(1-z)/2)]
    def zlog(z,side):
        return sum(a*ln(a)[side] for a in ((1+z)/2,(1-z)/2))
    counts=Counter()
    for z,h,k in product((R(1,8),R(1,4),R(1,3),R(1,2)),range(2,7),range(1,6)):
        if k>=h:continue
        t=R(h,12); u=R(k,12)
        rho=x(z,u)/x(z,t); rt=radius(z,t); ru=radius(z,u)
        assert 0<rho<1 and z<ru<rt<1
        assert x(z,u)**2+z*z==ru*ru and x(z,t)**2+z*z==rt*rt
        f=pair(z,t); g=pair(z,-t)
        assert matmul(f,g)!=matmul(g,f)
        assert mix(f,g,(1+rho)/2)==[list(row) for row in pair(z,u)]
        assert zlog(ru,1)-zlog(z,0)<=rho*rho*(zlog(rt,0)-zlog(z,1))
        counts['two_point_entropy']+=1
    return counts

def scan_probes():
    # X has independent symmetric signs. C is a binary observation whose law
    # varies with a fixed visible index. The probe Y observes one noisy sign.
    # Integrate first over the visible index by testing every value separately.
    counts=Counter()
    n=3
    for seed,e,noise in product(range(1,14),range(n),(R(1),R(1,5),R(1,10**8))):
        remain=[i for i in range(n) if i!=e]
        states=[]
        for x,c,q in product(product((-1,1),repeat=n),range(2),(-1,1)):
            w=R(1+((seed*(x[0]+x[1]*3)+2*x[2]+x[0]*x[2])%17),19)
            p=(w if c else 1-w)/16
            states.append((p,x,c,R(x[e])+q*noise))
        assert sum(p for p,*_ in states)==1
        def conditional(keys):
            m=defaultdict(lambda:R(0)); v=defaultdict(lambda:[R(0)]*n)
            for p,x,c,y in states:
                label=keys(c,y)
                m[label]+=p
                v[label]=vadd(v[label],[p*t for t in x])
            return {label:[a/m[label] for a in row] for label,row in v.items()}
        m=conditional(lambda c,y:c)
        b=conditional(lambda c,y:(c,y))
        mu={c:[R((i+1)*seed-7*c,11) for i in range(n)] for c in range(2)}
        before=after=gone=gain=scalar=R(0)
        cross=[R(0)]*n
        residual_covariance=[[R(0)]*n for i in range(n)]
        explained=[[R(0)]*n for i in range(n)]
        for p,x,c,y in states:
            a=m[c]; h=b[c,y]; ref=mu[c]
            before+=p*sum((a[i]-ref[i])**2 for i in range(n))
            after+=p*sum((h[i]-ref[i])**2 for i in remain)
            gone+=p*(a[e]-ref[e])**2
            gain+=p*sum((h[i]-a[i])**2 for i in remain)
            scalar+=p*(y-a[e])**2
            for i in remain:
                cross[i]+=p*(h[i]-a[i])*(y-a[e])
            for i,j in product(range(n),repeat=2):
                residual_covariance[i][j]+=p*(x[i]-a[i])*(x[j]-a[j])
                explained[i][j]+=p*a[i]*a[j]
        assert add(residual_covariance,explained)==eye(n)
        assert after-before==gain-gone
        assert scalar==residual_covariance[e][e]+noise**2<=2
        assert all(cross[i]==residual_covariance[i][e] for i in remain)
        assert dot(cross,cross)<=scalar*gain
        counts['probe_identities']+=1
        if dot(cross,cross)>0:counts['nonzero_cross_covariances']+=1
    return counts

def dyadic_martingale():
    counts=Counter()
    for J,seed in product(range(7),range(1,5)):
        raw=[(x,R(1+(x**2+seed*x)%17),R((7*seed*x**2+x+seed)%23,1+seed))
             for x in range(1<<(J+2))]
        total=sum(p for x,p,h in raw)
        paths=[(x,p/total,h) for x,p,h in raw]
        def mean(k):
            d=Counter(); z=Counter()
            for x,p,h in paths:d[x>>k]+=p; z[x>>k]+=p*h
            return {x:z[x>>k]/d[x>>k] for x,p,h in paths}
        hk=[mean(k+1) for k in range(J+2)]
        z=[sum(p*t[x]**2 for x,p,h in paths) for t in hk]
        loss=sum(p*(hk[j][x]-hk[j+2][x])**2 for x,p,h in paths for j in range(J))
        loss+=z[J]
        assert loss==z[0]+z[1]-z[J+1]
        assert loss<=2*sum(p*h*h for x,p,h in paths)
        counts['nested_projection_sums']+=1
    return counts

def difference_energy(f,v,u,w):
    # E[(f'_u(X+Y)-f'_w(X))²] for Var X=v-w, Var Y=w-u.
    coeff=Counter()
    for i,a in deriv(smooth(f,u)).items():
        for j in range(i+1):
            coeff[i-j,j]+=a*comb(i,j)
    for i,a in deriv(smooth(f,w)).items():
        coeff[i,0]-=a
    out=R(0)
    for ((i,j),a),((k,l),b) in product(coeff.items(),repeat=2):
        if a and b and (i+k)%2==0 and (j+l)%2==0:
            out+=a*b*gaussian_moment(i+k)*gaussian_moment(j+l)*(v-w)**((i+k)//2)*(w-u)**((j+l)//2)
    return out

def dyadic_heat():
    counts=Counter()
    v=R(3,4)
    for J,degree,A in product((0,1,2,4,7),(1,3,4,6),(R(2),R(5),R(10))):
        f={i:R((degree+7*i+i*i)%19-9,1+i) for i in range(degree+1)}
        B=energy(f,v); dB=deriv(B)
        def b(t):return evalpoly(B,t)
        def d(t):return -evalpoly(dB,t)
        def s(j):return R(2)**j/(A*2**(J+5))
        def r(j):return A*s(j)
        def u(j):return r(j)+s(j)
        rem_total=diff_total=R(0)
        for j in range(J+1):
            for k in ([j,j+2] if j<J else [j]):
                remainder=residual(f,v,r(k),s(j))
                drop=b(r(k)-A*s(j)/2)-b(r(k))
                assert 0<=remainder<=4*drop/(A*A)
                assert 0<=drop<=b(r(k-1))-b(r(k))
                rem_total+=remainder
                counts['precise_remainders']+=1
            if j<J:
                U=r(j+2)+s(j)
                assert u(j+1)<=U<v
                diff=difference_energy(f,v,u(j),U)
                assert diff==d(u(j))-d(U)>=d(u(j))-d(u(j+1))>=0
                diff_total+=s(j)*diff
                counts['dyadic_gradient_differences']+=1
        diff_total+=s(J)*d(u(J))
        assert rem_total<=8*(b(r(-1))-b(r(J+1)))/(A*A)
        rhs=sum(s(j)*(d(u(j))-d(u(j+1))) for j in range(J))+s(J)*d(u(J))
        lhs=sum(s(j)*d(u(j)) for j in range(J+1))
        assert lhs+s(0)*d(u(0))==2*rhs
        assert b(u(0))-b(u(J))<=(A+1)*lhs<=2*(A+1)*diff_total
        counts['heat_aggregates']+=1
    return counts

def scalar_tests():
    counts=Counter()
    for v,h in product((R(8,9),R(1),R(6,5),R(2)),range(-64,65)):
        l=R(h,512)
        if not l:continue
        assert -ln(1-2*l*v)[0]/2 <= l*v+8*l*l
        assert R(1,2) <= 1/(1-2*l*v)<=2
        counts['quadratic_probe_margins']+=1
    for ell in (R(500),R(2000),R(10**6),R(10**30)):
        for u in (1,3,10,10**3,10**10,10**100):
            # Uniform consequences from conditional cap threshold.
            theta=R(1,8*100**6*u**6)
            p=(4*theta*(25*ell+4*u)+ln(R(2))[1])/(ell/8-ln(R(2))[1])
            assert p<R(2,100)
            counts['entropy_margins']+=1
    return counts

if __name__=='__main__':
    counts=entropy_matrices()+binary_entropy()+scan_probes()+dyadic_martingale()+dyadic_heat()+scalar_tests()
    print(json.dumps(dict(status='passed',**counts),indent=2))
