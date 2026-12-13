"""Numerical checks for the weighted hinge optimum on the T53 support."""
import json
import sys
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

sys.dont_write_bytecode = True
here = Path(__file__).resolve().parent
if not (here / 'official142_weighted_hinges.py').exists():
    sys.path.insert(0, str(here.parent.parent / 'verification' / 'scripts'))
else:
    sys.path.insert(0, str(here))
import official142_weighted_hinges as old

n, P, m = old.n, old.P, old.refine
gmin, gmax = old.gmin, old.gmax
ceildiv = old.ceildiv
R = 10**9
N = m*n
q = 1024
rates = [109,108,108,107,105,103,101,100,98,97,96,95,95,94,93,91,
         90,89,91,92,94,95,97,98,100,102,104,106,108,110,112,114]


def activations(T, f, e, cc, hh):
    # Upper bound for M(s_l), using height units 1/(4P).
    U = [2*T[max(0, j-n//2)] for j in range(n+1)]
    E = [4*j*(P//n)+2*(e[j//2]+e[(j+1)//2]) for j in range(n+1)]
    H = [ceildiv(2*(hh[j*m//2]+1), m) for j in range(n+1)]
    Eright, Hright = E[1:], H[1:]
    upper = []
    for l in range(q+1):
        pc = min(n*q*v+j*l*cc for j,v in enumerate(f[:n//4+1]))
        A = [ceildiv(4*pc+2*j*l*cc, n*q) for j in range(1,n+1)]
        s = 0
        for a,u,h,b in zip(A,U,Hright,Eright):
            s += max(0,a-u)+max(0,min(a,h)-u)+max(0,min(a,b)-u)
        upper.append(ceildiv(R*s*gmin.denominator, 2*n*16*P*gmin.numerator))
    assert upper == sorted(upper) and upper[-1] < R
    return upper


def log_lower(x,y):
    # floor the first 16 positive terms.
    a,b = x-y, x+y
    z = old.M*a//b
    s = 0
    for j in range(16):
        s += z//(2*j+1)
        z = z*a*a//(b*b)
    return 2*s


def c_data(T,f,idx,j):
    u,t=divmod(j,m)
    h=m*T[u]+(t*(T[u+1]-T[u]) if t else 0)
    i=idx[j]
    return 2*n*(h-2*m*f[i]), P*(N+2*j+4*m*i)


def bounds(T,f,k,cc,idx,upper):
    def bins(j):
        a,b = c_data(T,f,idx,j)
        assert 0 <= a*P <= cc*b
        return min(31,(32*a*P)//(cc*b)), ceildiv(q*a*P,cc*b)
    area = cost = 0
    for j in range(k*m,N//2):
        # largest derivative denominator, smallest tau
        i = idx[j+1]
        z=2*(j+m*i)
        y=N+2*j+4*m*i
        tau = z*log_lower(y,z)*R//(2*N*old.M)
        # T node values use units 1/(2P).
        u=j//m
        t2=n*(T[u+1]-T[u])
        a,b=c_data(T,f,idx,j+1)
        Y=N+2*(j+1)+4*m*idx[j]
        deriv=(t2*b-a*P)*2*N*R//(P*b*Y)
        left=bins(j)[0]
        right, level=bins(j+1)
        term = tau*deriv*(R-upper[level])*gmax.denominator
        area += isqrt(term//(4*R*gmax.numerator))
        # upper cost of one explicit rate schedule
        i=idx[j]
        z=2*(j+1+m*i)
        y=N+2*(j+1)+4*m*i
        tau = ceildiv(R*z*old.log_upper(y,z),2*N*old.M)+R//10000000
        cost += ceildiv(100*tau,min(rates[left:right+1]))
    return area,cost


def achieved(T,f,e,cc,hh):
    # T57 with 32 rate bins. Retain fine-grid formulas unchanged.
    s=old.slopes
    U=[2*T[max(0,j-n//2)] for j in range(n+1)]
    edge=[4*j*(P//n)+2*(e[j//2]+e[(j+1)//2]) for j in range(n+1)]
    H=[2*hh[j*m//2]//m-ceildiv(3*P,4*n*n) for j in range(n+1)]
    total=0
    last=None
    for l in range(s+1):
        pc=min(n*s*v+j*l*cc for j,v in enumerate(f[:n//4+1]))
        A=[(4*pc+2*j*l*cc)//(n*s) for j in range(n+1)]
        now=[]
        for t in (None,edge,H):
            heights=[(A[j] if t is None else min(A[j],t[j]))-U[j] for j in range(n+1)]
            now.append([x+y for x,y in zip(heights,heights[1:])])
        if l:
            total+=rates[32*(l-1)//s]*sum(max(0,x+y) for p,r in zip(last,now) for x,y in zip(p,r))
        last=now
    return total


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Run without optimization")
    k,f,e,B,V,T,cc=old.profile()
    hh,idx,_=old.heights(T,f,cc,k,m)
    upper=activations(T,f,e,cc,hh)
    area,cost=bounds(T,f,k,cc,idx,upper)
    activ=achieved(T,f,e,cc,hh)
    Cw = F(cc,P)*F(sum(rates),3200)
    mu = F(activ*cc,100*2*n*old.slopes*16*P*P)/(4*gmax)
    D = F(area,N*R)
    Q = F(cost,N*R)/(4*gmin)
    z=(1-gmax)/(1+gmax)
    loglow=2*sum(z**(2*i+1)/(2*i+1) for i in range(20))
    loghigh=F('2.202213')**2/4
    Q0,mu0=F('.1124402'),F('.0480124')
    assert (n,m,old.slopes,old.M)==(2400,32,128,10**20)
    assert (gmin,gmax)==(F('.297471903'),F('.297475'))
    assert len(rates)==32 and min(rates)==89 and max(rates)==114
    assert F(3,2)/F('.89')**2<2
    assert (area,cost,activ)==(19963752718209,10275161240390,2597092675907194794)
    assert Cw==F('.6491440555211875') and Q<Q0 and mu>mu0
    assert F('.495445')**4*loghigh < 16*D**4
    assert 16*((Cw-mu0)*Q0)**2 < F('.495521')**4*loglow
    print(json.dumps(dict(I=area,guard=cost,activation=activ,mu=float(mu),Cw=float(Cw),Q=float(Q),
            lower=2*float(D)/float(loghigh)**.25, upper=2*float((Cw-mu0)*Q0)**.5/float(loglow)**.25)))
