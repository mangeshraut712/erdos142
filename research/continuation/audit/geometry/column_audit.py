"""Independent enumeration by increasing representatives and exact polynomial checks."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import floor
import json
import sympy as sy

checks=Counter()


def threshold(q):
    h=(q+1)//2
    e0=(h-1)**2//4
    best=(F(-1),())
    def visit(S,e,ban):
        nonlocal best
        m=len(S)
        checks["rectified_even" if q%2==0 else "rectified_odd"] += 1
        assert m <= h
        if m<h:
            v=F(e0-e,h-m)
            if v>best[0]: best=(v,S)
        else:
            assert e>=e0
        assert 16*e >= q*q - 4*q*(q-2*m) - 32*q
        for z in range(S[-1]+1,q):
            if ban >> z & 1: continue
            if any((2*z-x)%q in S and 2*z-x>=q for x in S): continue
            if any((2*x-z)%q in S and 2*x-z<0 for x in S): continue
            if not q%2 and z-q//2 in S: continue
            qban=ban
            for x in S:
                if 2*x-z<0:qban |= 1<<((2*x-z)%q)
                # A future center y greater than z with endpoints x,z.
                if not (x+z+q)%2: qban |= 1<<((x+z+q)//2)
            if not q%2:qban |= 1<<(z+q//2)
            count=sum(2*x-z in S for x in S)
            visit(S+(z,),e+count,qban)
    visit((0,),0,1<<(q//2) if q%2==0 else 0)
    return str(best[0]),best[1]


def symbolic():
    x,t,u=sy.symbols("x t u")
    F0=lambda x,t:(7+(1-t)*x-7/(4*x))/(8-t)
    a=7/(6+t)
    b=14/(4+3*t)
    w=(7+2*x*(1-t))/(8-t)
    p=(1-t)*x*x-7*x+sy.Rational(21,4)
    q=u-(u*u+7*(u-1)**2/(1-t))/(4*x)
    equalities=[
        q.subs(u,w)-F0(x,t),sy.diff(q,u).subs(u,w),w.subs(x,a)-a,w.subs(x,b)-b/2,
        F0(b,t)-sy.Rational(3,2)*F0(b/3,9*t/2),
        2*x**sy.Rational(5,2)*sy.diff(F0(x,t)/sy.sqrt(x),x)*(8-t)-p,
        F0(3,sy.Rational(2,9))-sy.Rational(9,8)]
    for expr in equalities:
        assert sy.simplify(expr)==0
        checks["symbolic_identities"]+=1
    for j in range(1,16):
        tau=F(2,9)**j
        for i in range(41):
            z=(1-F(i,40))*7/(6+tau)+F(i,40)*14/(4+3*tau)
            lam=z/3**j
            D=F(2,3)**j*F0(z,tau)
            if lam == 1:assert D==F(3,4)
            elif 4*lam >=3:assert D>1-1/(4*lam)
            else:assert D**2 > F(16,27)*lam
            checks["strict_samples"]+=1


def ordered(q,U):
    return sum((2*b-a)%q in U for a in U for b in U)


def parity():
    for q in range(3,23):
        s=q//2
        pairs=[(x,q-x) for x in range(1,s+1)] if q%2 else [(x,x+s) for x in range(s)]
        for row in product(*pairs):
            U=set(row)
            f=ordered(q,U)
            if q%2:
                assert 2*f == s*(s+1)-2*sum((2*x)%q in U for x in U)
                rem=q-2
            else:
                c=sum(x%2 for x in U)
                if abs(2*c-s)>1: continue
                assert f == c*c+(s-c)**2
                rem=q-1
            for y in U:
                assert f-ordered(q,U-{y})<=rem
                checks["exact_deletions_even" if not q%2 else "exact_deletions_odd"]+=1


if __name__=='__main__':
    symbolic()
    parity()
    values={q:threshold(q)[0] for q in range(3,32)}
    print(json.dumps(dict(checks=checks,thresholds=values),indent=2))
