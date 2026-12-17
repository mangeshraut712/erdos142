"""Finite algebra for the analytic parity construction, Python standard library."""
from math import factorial as fact, comb
from fractions import Fraction as F


def product(z,*args):
    a=[z]
    for b in args:
        c=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):c[i+j]+=x*y
        a=c
    return a

def squarefactor(D):
    m=D+1;s=D//3;n=m+s;r=m-3*s
    I=F(fact(2*m)*fact(2*s),fact(m)*fact(s)*fact(n))
    U=12*s+r*r-r+6
    a=[(-1)**j*comb(m,j) for j in range(m+1)]
    b=[comb(s,j) for j in range(s+1)]
    C=product(1,a,b,[1,1,1])
    t=I*F(U,(n+1)*(n+2))
    assert sum(v*v for v in C)==t and sum(abs(v) for v in C)**2<=4*3**D
    return t*F(n+3,4*3**D)

def inequalities():
    for r in (1,2,3):
        h=lambda a:[2*r+a,6]
        u=lambda a:[r*r-r+6+a,12]
        n=lambda a:[r+a,4]
        denominator=product(27,n(3),n(3),n(4),n(5),n(6),u(0))
        numerator=product(16,h(1),h(3),h(5),[1,2],n(7),u(12))
        diff=[x-y for x,y in zip(denominator,numerator)]
        assert min(diff[:-1])>0 and diff[-1]==0
        print('DESCENT',r,*diff)
        for s in (1,2,4,7,10):
            val=lambda a:sum(c*s**i for i,c in enumerate(a))
            D=3*s+r-1
            assert F(val(numerator),val(denominator))==squarefactor(D+3)/squarefactor(D)
    for D in (3,4,5):
        z=squarefactor(D)
        assert z<1
        print('BASE',D,z)
    assert F(39,2) > F(4,3)**10
    assert F(5,2)**2 > F(4,3)**3
    assert product(1,[1,1,1],[-1,1],[-1,1])==[1,-1,0,-1,1]
    for D in range(3,257):
        assert 0<squarefactor(D)<1
    print('FINITE-MASS 3 256 OK')
    for D in [4,8,16,32,64,128,256,512,1024,2048]:
        u=(D+19)//20
        k=3*D+1+u
        assert k-3*(D//3)>=3*(D+2)//2
        print('BOUND',D,k,3**(D//2))
if __name__=='__main__':
    assert __debug__
    inequalities()
