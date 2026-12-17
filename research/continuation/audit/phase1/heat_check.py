#!/usr/bin/env python3
"""Independent exact computations for HEAT_TRANSFER.tex.

Univariate polynomials are sparse dictionaries. The broad energy identities
hold as polynomial identities, not by floating-point quadrature.
"""
from collections import Counter
from fractions import Fraction as R
from itertools import product
from math import comb,prod
import json
from gaussian_check import eye,dot,add,tr,scale,det,inv,mulvec,quad,vadd,vsub
from threshold_check import ln

def gaussian_moment(j):
    if j%2:return R(0)
    return R(prod(range(1,j,2)))

def cleaned(x):
    return {k:v for k,v in x.items() if v}

def deriv(f):
    return cleaned({i-1:i*a for i,a in f.items() if i})

def evalpoly(f,t):
    return sum(a*t**i for i,a in f.items())

def smooth(f,t):
    out=Counter()
    for i,a in f.items():
        for j in range(0,i+1,2):
            out[i-j]+=a*comb(i,j)*gaussian_moment(j)*t**(j//2)
    return cleaned(out)

def second(f,v):
    out=R(0)
    for (i,a),(j,b) in product(f.items(),repeat=2):
        if (i+j)%2==0:
            out+=a*b*gaussian_moment(i+j)*v**((i+j)//2)
    return out

def energy(f,v):
    # E[(E f(X_{v-r}+Y_r) | X_{v-r})²] as an exact polynomial in r.
    pieces=Counter()
    for i,a in f.items():
        for j in range(0,i+1,2):
            pieces[(i-j,j//2)]+=a*comb(i,j)*gaussian_moment(j)
    ans=Counter()
    for ((i,u),a),((j,t),b) in product(pieces.items(),repeat=2):
        if (i+j)%2:continue
        k=(i+j)//2
        coeff=a*b*gaussian_moment(i+j)
        for h in range(k+1):
            ans[u+t+h]+=coeff*comb(k,h)*(-1)**h*v**(k-h)
    return cleaned(ans)

def residual(f,v,r,s):
    # Direct expansion of f_r(X+Y)-f_{r+s}(X)-Y f'_{r+s}(X).
    z=Counter()
    for i,a in smooth(f,r).items():
        for j in range(i+1):
            z[i-j,j]+=a*comb(i,j)
    for i,a in smooth(f,r+s).items():
        z[i,0]-=a
        if i:z[i-1,1]-=i*a
    out=R(0)
    for ((i,j),a),((k,l),b) in product(z.items(),repeat=2):
        if (i+k)%2==0 and (j+l)%2==0:
            out+=a*b*gaussian_moment(i+k)*gaussian_moment(j+l)*(v-r-s)**((i+k)//2)*s**((j+l)//2)
    return out

def polynomial_trials():
    counts=Counter()
    v=R(3,4)
    for degree,seed in product(range(8),range(1,4)):
        f={i:R((seed*11+i*i*5)%19-9,1+i) for i in range(degree+1)}
        B=energy(f,v)
        Bp=B; g=f
        for k in range(1,degree+3):
            Bp=deriv(Bp); g=deriv(g)
            assert Bp=={i:(-1)**k*a for i,a in energy(g,v).items()}
            counts['heat_derivative_identities']+=1
        for A,s in product((R(1),R(20),R(1000)),(R(1,4000),R(1,10**6))):
            r=A*s
            assert r+s<v
            assert smooth(smooth(f,r),s)==smooth(f,r+s)
            assert evalpoly(B,r)==second(smooth(f,r),v-r)
            rem=residual(f,v,r,s)
            assert rem==evalpoly(B,r)-evalpoly(B,r+s)+s*evalpoly(deriv(B),r+s)
            assert 0<=rem<=s*s*evalpoly(deriv(deriv(B)),r)/2
            assert rem<=4*evalpoly(B,r-A*s/2)/A**2
            assert evalpoly(B,r)-evalpoly(B,2*r)<=-r*evalpoly(deriv(B),r)
            counts['heat_remainders']+=1
    return counts

def matrix_trials():
    counts=Counter()
    for n,seed,q in product((1,2,3,4),range(1,5),(1,3)):
        idx=range(n)
        def family(tag):
            return [[[R(((a+1)*(b+1)+(a+b)*tag+j*seed+tag)%17-8,seed+3)
                       for b in idx] for a in idx] for j in range(q)]
        Rj=family(1); Sj=family(3)
        x=[R((a*seed+3)%9-4,2) for a in idx]
        C=max(sum(B[a][b]**2 for B in T for b in idx)
              for a in idx for T in (Rj,Sj))
        for h in range(5):
            m=2*h
            for i in range(m+1):
                left=sum(Rj[j][a][b]*Sj[j][b][a]*x[a]**i*x[b]**(m-i)
                    for a,b,j in product(idx,idx,range(q)))
                assert abs(left)<=C*sum(t**m for t in x)
                counts['matrix_derivative_terms']+=1
    return counts

def completion_trials():
    counts=Counter()
    mats=[[[R(3),R(1)],[R(1),R(2)]],
          [[R(2),R(-1,2)],[R(-1,2),R(4)]],
          [[R(1,10),R(0)],[R(0),R(5)]]]
    centers=[[R(0),R(0)],[R(21,5),R(-3,11)],[R(10**20),R(-10**24)]]
    for A,B,a,b,z in product(mats,mats,centers,centers,centers):
        R0=inv(A); R1=inv(B); U=inv(add(R0,R1))
        center=mulvec(U,vadd(mulvec(R0,a),mulvec(R1,b)))
        assert det(U)*det(add(A,B))==det(A)*det(B)
        assert quad(R0,vsub(z,a))+quad(R1,vsub(z,b))==(
             quad(inv(U),vsub(z,center))+quad(inv(add(A,B)),vsub(a,b)))
        counts['square_completions']+=1
        # Pair of residual draws at a common center.
        j=vsub(b,a); mid=[v/2 for v in vadd(a,b)]
        assert quad(R0,vsub(a,z))+quad(R0,vsub(b,z))==(
             quad(scale(R(1,2),R0),j)+quad(scale(R(2),R0),vsub(z,mid)))
        counts['paired_draws']+=1
    return counts

def noise_trials():
    counts=Counter()
    for theta,sratio,epsratio,tcratio in product((R(1,100),R(1,10**6)),
              (R(1,8),R(1,100),R(1,10**5)),(R(1,10**3),R(1,10**10)),(R(1,2),R(3,4),R(1))):
        s=theta*sratio; eps=s*epsratio; tc=tcratio*theta
        first=1/s-1/theta
        second=1/eps-1/s
        nu=1/second
        assert first+second==1/eps-1/theta
        assert R(251,1000)*s+nu<=R(26,100)*s
        sig=1/(1/s+1/tc-1/theta)
        assert sig>=R(88,100)*s
        assert 1/(1/sig+1/(nu+s))>=eps/4
        for x,y,u in product((R(-5,3),R(0),R(7,8)),repeat=3):
            m=(first*x+second*y)/(first+second)
            assert first*(x-u)**2+second*(y-u)**2==(
                   (first+second)*(m-u)**2+first*second/(first+second)*(x-y)**2)
            # Equivalent regression sufficient statistic B.
            gain=1-s/theta
            assert gain*gain/first==s-s*s/theta
            assert gain*x==s*first*x
            counts['precision_combinations']+=1
        assert ln(1+(sig+nu)/s)[0]/2-R(13,100)>R(1,10)
        counts['conditional_cost_margins']+=1
    return counts

def constants():
    # L-exponents of deterministic errors in the conditional rounding.
    assert -60+6+12<=-40
    assert -60+6<=-54
    assert -700-(-600)<-30
    assert -700-1>=-710
    assert -125+20+1<=-19 and -20+1<=-19
    assert R(16,3)<6
    return 6

if __name__=='__main__':
    result=completion_trials()+matrix_trials()+noise_trials()+polynomial_trials()
    result['constant_margins']=constants()
    print(json.dumps(dict(status='passed',**result),indent=2))

