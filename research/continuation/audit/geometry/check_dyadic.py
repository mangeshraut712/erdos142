"""Rational bounds and finite algebra checks for dyadic_rank.tex.

No transcendental values, roots, or floating-point conversions enter the
certificate. The independent Ruby implementation verifies the integer
enclosures for the transcendental constants by a different method.
"""
from fractions import Fraction as Q
from itertools import product
from math import comb
import json
assert __debug__

def logarithm(t):
    assert Q('0.2')<=t<=5
    y=(t-1)/(t+1)
    v=2*sum(y**j/j for j in range(1,100,2))
    e=2*abs(y)**101/(101*(1-y*y))
    return v-e,v+e

def exponential(t):
    if t<0:
        a,b=exponential(-t)
        return 1/b,1/a
    assert 0<=t<=4
    a=b=Q(1)
    for k in range(1,42):
        a*=t/k
        b+=a
    return b,b+a*t/(42-t)

def const_checks():
    x=Q('.228825')
    y=(1-x)/2
    u,v,r=Q('2.211411'),Q('2.026691'),Q('.3291773')
    z=Q('.833845')
    H=lambda p:-p*logarithm(p)[0]-(1-p)*logarithm(1-p)[0]
    h=H(y)
    assert h<logarithm(Q('1.947864'))[0]
    score=[H(x)+h-logarithm(Q(4))[0]]
    for l,t,w in [(u,r,0),(v,1-2*r,h-logarithm(Q(2))[0])]:
        score.append(l*t+logarithm(1-exponential(-l)[0])[1]-logarithm(l)[0]+w)
    assert max(score)<logarithm(z)[0]
    low,high=logarithm(z)
    assert Q('1.205679')**2 < -8*high <= -8*low < Q('1.205680')**2
    def f(t):
        E=exponential(t/3)
        U,V=exponential(-t)
        # derivative of e^(t/3)(1-e^(-t))/t
        a,b=(1-U)/t,(1-V)/t
        F,G=E[0]*b,E[1]*a
        dl=Q(1,3)-1/t+U/(1-U)
        dh=Q(1,3)-1/t+V/(1-V)
        return F,G,min(F*dl,G*dl),max(F*dh,G*dh)
    assert f(Q('2.14'))[3]<0
    a,b,c,d=f(Q('2.15'))
    assert a>Q('.84143') and 0<c<=d<Q('.000051')
    assert a-d/100>Q('.84142')
    # Upper rational checks of each proposal in 1e-10 units.
    out=[]
    for s in score:
        low,t=8338444000,8338450000
        assert s>logarithm(Q(low,10**10))[1] and s<logarithm(Q(t,10**10))[0]
        while t-low>1:
            mid=(t+low)//2
            if s>logarithm(Q(mid,10**10))[0]:low=mid
            else:t=mid
        out.append(t)
    return dict(rank_upper_1e10=out,universal_numerator=833845,
                coefficient_1e6=[1205679,1205680],prior_lower_1e5=84142)

def monomials(q):
    """Moebius transform the truth table and recover weighted degrees."""
    k=q.bit_length()-1
    width=3*k-1
    data=[]
    for y in range(q//2):
        for x in range(q):
            for z in range(q):data.append(int((x+z-2*y)%q==0))
    for j in range(width):
        for i in range(1<<width):
            if i>>j&1:data[i]^=data[i^(1<<j)]
    degree=lambda i:2*(i>>(2*k))+(i>>k)%q+i%q
    terms=[degree(i) for i,a in enumerate(data) if a]
    assert max(terms)<=q-1
    return [q,len(data),len(terms),max(terms)]

def exact_rank(rows):
    pivots={}
    for x in rows:
        while x:
            k=x.bit_length()-1
            if k in pivots:x^=pivots[k]
            else:
                pivots[k]=x
                break
    return len(pivots)

def local(q):
    # Exhaustive finite test of all g on one layer of q sites, q<=16.
    d=q.bit_length()-1
    maxr=[0]*(d+1)
    for mask in range(1,1<<q):
        p=mask
        for i in range(d):
            c=1<<i
            p^=sum(1<<(j+c) for j in range(q) if not j&c and p>>j&1)
        degree=max(j.bit_count() for j in range(q) if p>>j&1)
        r=exact_rank([sum(((mask>>(a^b))&1)<<b for b in range(q)) for a in range(q)])
        assert r<=2*sum(comb(d,i) for i in range(degree//2+1))
        maxr[degree]=max(maxr[degree],r)
    return [d,(1<<q)-1,maxr]

def grid_codes():
    out=[]
    for k,n,q in [(1,3,4),(2,4,8),(3,4,4)]:
        count=passed=checked=0
        for mat in product(range(1<<k),repeat=n):
            count+=1
            w=min(sum((x&row).bit_count()&1 for row in mat) for x in range(1,1<<k))
            if not w:continue
            passed+=1
            for v in product(range(q),repeat=k):
                if not any(v):continue
                y=[sum(v[i] for i in range(k) if r>>i&1)%q for r in range(1<<k)]
                assert sum(y[r]!=0 for r in mat)>=w
                if any(2*x%q for x in v):
                    assert sum((2*y[r])%q!=0 for r in mat)>=w
                    for m in range(1,q,2):
                        assert sum((2*m*y[r])%q!=0 for r in mat)>=w
                checked+=1
        out.append([k,n,q,count,passed,checked])
    return out

if __name__=='__main__':
    data=dict(bounds=const_checks(),codes=grid_codes(),truth_tables=[monomials(1<<k) for k in range(2,7)],
              ranks=[local(1<<d) for d in range(1,5)])
    print(json.dumps(data,indent=2,sort_keys=True))
