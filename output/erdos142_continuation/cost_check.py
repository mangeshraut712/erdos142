"""Finite exact diagnostics for cost.tex. All asymptotic arguments are in the note."""
import json
from fractions import Fraction as F
from math import comb, factorial, prod
import lifts_check as lib

if not __debug__:
    raise RuntimeError("Keep assertions enabled.")

def projection():
    # H=(E-1)^(D+1)(AE-1). Generate nonintegral continuations
    # with integral initial differences on exactly k slots. The projection
    # below is M_0 x - U w, multiplied by A^k, with U=(-A)^(D+1).
    cases = cleared = fractional = 0
    for D in [1,2,3,4,8,16]:
        r=D+1
        k=3*D+3
        for A in range(2,10):
            for start in [-5,1,7]:
                M0=(A-1)**r
                U=(-A)**r
                w=[F(start*A**(k-r-1), A**i) for i in range(2*k)]
                x=[F(2*j+1,13) for j in range(r)]
                for t in w:
                    x.append(t-sum((-1)**(r-j)*comb(r,j)*x[-r+j] for j in range(r)))
                assert all(t.denominator==1 for t in w[:k-r])
                assert all((A**j*t).denominator==1 for j,t in enumerate(w))
                fractional+=sum(t.denominator!=1 for t in w[k-r:k])
                M=A**k*M0
                P=[M*x[i]-A**k*U*t for i,t in enumerate(w)]
                for i in range(k):
                    assert (M*x[i]-P[i]).denominator==1
                    cleared+=1
                for _ in range(r):
                    P=[b-a for a,b in zip(P,P[1:])]
                assert not any(P)
                cases+=1
    assert fractional>0
    return dict(cases=cases,congruences=cleared,extra_fractional_differences=fractional)

def prime_norms():
    count = 0
    for p in (2,3,5,7,11):
        phi=(1,)*p
        for D in (1,2,4):
            for a in (0,1,2,3):
                # J=2z-3 has no zeros on the circle. The norm is
                # p^(D+1+a(p-2)) times |2^p Phi_p(3/2)/2|.
                H=lib.multiply(lib.multiply(lib.power(lib.DELTA,D+1),lib.power(phi,a)),(-3,2))
                f=tuple(H[j]*comb(j,a) for j in range(a,len(H)))
                rows=[]
                for j in range(p-1):
                    _,r=lib.divide((0,)*j+f,phi)
                    rows.append(r+(0,)*(p-1-len(r)))
                value=abs(lib.determinant(rows))
                assert value==p**(D+1+a*(p-2))*(3**p-2**p)
                assert value<=(sum(map(abs,H))*(len(H)-1)**a)**(p-1)
                count+=1
    return count

def schedules():
    stages=eligible=0
    for n in [*range(2,129),256,512,1024,2048]:
        m=n//4
        assert prod(n-j for j in range(m+1,n-1))==factorial(n-m-1)
        for k in ((1<<(n-1))+1,1<<n):
            for j in range(n-1):
                D=1<<j
                stages+=1
                if j<=m:
                    assert D**4<=2*k
                else:
                    assert D**4>k
                h=min(D,lib.cube_root(k//D))//8
                assert (8*h)**3*D<=min(D**4,k)<(8*h+8)**3*D
                if h<2:
                    continue
                eligible+=1
                R=8*h*h
                b=(D+h)//h
                assert h*(h+3)<2*(R+1)
                assert h*16>=min(D,lib.cube_root(k//D))
                assert 2*b*R**2<=384*D*h**3 and 4*384*D*h**3<=3*k
    assert eligible>0
    return dict(stages=stages,eligible=eligible)

if __name__=="__main__":
    print(json.dumps(dict(projection=projection(),prime_norms=prime_norms(),schedule=schedules(),
                          status="PASS"),sort_keys=True,indent=2))
