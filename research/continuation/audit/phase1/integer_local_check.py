#!/usr/bin/env python3
"""Independent scalar checks of INTEGER_LOCAL.tex, including optional truncation."""
from fractions import Fraction as F
from math import factorial,prod
from itertools import product
from collections import Counter
from random import Random
import json

def expansions(c):
    terms={}
    # t=s^(-1/2), cubic through quintic
    for a,b,d in product(range(4),repeat=3):
        t=a+2*b+3*d
        j=3*a+4*b+5*d
        if t>3:continue
        weight=F(1,factorial(a)*factorial(b)*factorial(d)*6**a*24**b*120**d)
        terms[a,b,d]=(t,j,weight)
    assert len(terms)==7
    ev={}
    for (a,b,d),(t,j,q) in terms.items():
        if j%2==0:
            ev[a,b,d]=q*(-1)**(j//2)*prod(range(1,j,2))
    assert ev=={(0,0,0):1,(0,1,0):F(1,8),(2,0,0):F(-5,24)}
    c["taylor_terms"]=len(terms)
    c["integrated_terms"]=len(ev)
    # Relative collision exponents N s^(9/2)/r² when s≤N^(1/5),
    # and s^4/r when s≤r^(1/4).
    assert 1+F(9,2)*F(1,5)-2==F(-1,10)
    assert 4*F(1,4)==1
    for s in range(7,3001):
        assert s-2*(s//3)>=F(s,3) and s-4*(s//5)>=F(s,5)
        assert min((i//2+(s-i)//2) for i in range(s+1))>=2
        assert s-4>=3
        c["length_checks"]+=1

def conv(a,b):
    out=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]+=x*y
    return out

def norm(a):
    return [F(v,sum(a)) for v in a]

def tests(c):
    rng=Random(312)
    for n in range(2,15):
        for _ in range(12):
            p=norm([rng.randint(1,6) for j in range(n)])
            q=norm([rng.randint(1,6) for j in range(n)])
            cap=F(rng.randint(2,10),5*n)
            a=[v if v<=cap else F(0) for v in p]
            b=[v-w for v,w in zip(p,a)]
            v=[u if u<=cap else F(0) for u in q]
            z=[u-w for u,w in zip(q,v)]
            R=[x+y for x,y in zip(conv(a,q),conv(b,v))]
            assert R==[x-y for x,y in zip(conv(p,q),conv(b,z))]
            assert sum(R)==1-sum(b)*sum(z)
            assert max(R)<=2*cap
            assert sum(x*x for x in R)<=2*cap
            c["minorants"]+=1
            # Joint pair with prescribed equal marginals by diagonal plus independent redraw.
            delta=F(rng.randrange(6),5)
            pi={(i,j):(1-delta)*p[i]*p[j]+delta*(i==j)*p[i]
                for i in range(n) for j in range(n)}
            Q=[sum(a for (i,j),a in pi.items() if i+j==s) for s in range(2*n-1)]
            A=sum(v*v for v in Q)
            assert sum(pi[i,i] for i in range(n))**2<=n*A
            for t in [F(1,5),F(1),F(2),F(5)]:
                bad=sum(a for (i,j),a in pi.items() if Q[i+j]>t/n)
                assert bad*t<=n*A
                retained={x:a for x,a in pi.items() if x[0]!=x[1] and Q[sum(x)]<=t/n}
                assert all(a<=t/n for a in retained.values())
                c["truncations"]+=1
if __name__=="__main__":
    c=Counter()
    expansions(c);tests(c)
    print(json.dumps(dict(status="passed",**c),indent=2))
