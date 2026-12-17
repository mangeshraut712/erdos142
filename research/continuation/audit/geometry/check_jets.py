"""Exact finite tests for identities used in jet_encoding.tex, 14 December.

The estimates in the manuscript are asymptotic arguments. The checks below
exercise their local algebra, without trying to exhaust arbitrarily large k.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm, comb
import json
from random import Random
import sympy
from sympy.matrices.normalforms import hermite_normal_form

rng=Random(1421214)
checks=Counter()

def mul(a,b):
    out=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out

def shifted(a,h):
    out=[F(0)]*len(a)
    for v,c in enumerate(a):
        for u in range(v+1):
            out[u]+=c*comb(v,u)*h**(v-u)
    return out

def jet(a,j,t):
    return sum(c*comb(v,j)*t**(v-j) for v,c in enumerate(a) if v>=j)

def row(n,j,t):
    return [comb(v,j)*t**(v-j) if v>=j else 0 for v in range(n)]

def inverse_column(m,a,u):
    # Build the cardinal basis polynomial in ascending powers of X.
    high=shifted([F(0)]*u+[F(1)],-a)
    low=[F(1)]
    n=m[a]-u
    for b,w in m.items():
        if b==a: continue
        q=F(1,a-b)
        for _ in range(w):
            high=mul(high,[-b*q,q])
        low=mul(low,[comb(w+i-1,i)*(-q)**i for i in range(n)])[:n]
    return mul(high,shifted(low,-a))

def test_jets():
    for trial in range(35):
        n=rng.randrange(2,14)
        points=rng.sample(range(24),rng.randrange(2,min(7,n)+1))
        m={t:1 for t in points}
        for _ in range(n-len(points)): m[rng.choice(points)]+=1
        old=[]
        for t in points:
            for j in range(m[t]):
                basis=inverse_column(m,t,j)
                assert len(basis)<=n
                for z in points:
                    for i in range(m[z]):
                        assert jet(basis,i,z)==int((t,j)==(z,i))
                        checks['Hermite cardinal identities']+=1
                old.append(row(n,j,t))
        d=sympy.Matrix(old).det()
        expected=1
        for i,t in enumerate(points):
            for z in points[i+1:]: expected*=(z-t)**(m[t]*m[z])
        assert d==expected
        checks['confluent determinant identities']+=1
        coefs=[rng.randrange(-99,100) for _ in range(n)]
        for t in points:
            assert shifted(shifted(coefs,t),-t)==coefs
            checks['Taylor inversions']+=1
            for i in range(n):
                a=[coefs[v]*comb(v,i) for v in range(i,n)]
                for j in range(n-i):
                    assert jet(a,j,t)==comb(i+j,i)*jet(coefs,i+j,t)
                    checks['derivative compositions']+=1

def vp(n,p):
    assert n
    n=abs(n)
    v=0
    while n%p==0:
        v+=1
        n//=p
    return v

def flog(n,p):
    q=0
    while n>=p:
        n//=p
        q+=1
    return q

def test_aliases():
    for T in ([2*i for i in range(13)],[3*i for i in range(12)],
              [6*i for i in range(12)], [2,4,6,8,10,12,14,22,24,26,32,40],
              [1,2,3,4,8,12,14,17,21,26,33,45], [30*i for i in range(14)],
              [12*i for i in range(80)]):
        k=max(T)+1
        l=len(T)
        for n in (4,7,9):
            for j in range(1,n):
                rows=[row(n,i,t) for t in T for i in range(j)]
                H=hermite_normal_form(sympy.Matrix(rows).T)
                inv=H.inv()
                assert all(x.q==1 for x in inv*sympy.Matrix(rows).T)
                targets=sympy.Matrix([row(n,j,t) for t in T]).T
                co=inv*targets
                den=[lcm(*(int(x.q) for x in co[:,i])) for i in range(l)]
                for t,d in zip(T,den):
                    checks['denominator sites']+=1
                    if d>1: checks['nonunit denominators']+=1
                    if j*l>=10*n: checks['sites meeting the good-stage threshold']+=1
                    for p in sympy.factorint(d):
                        assert j*len({u%p for u in T})<n
                        tot=sum(vp(a-b,p) for a in T for b in T if a!=b)
                        assert vp(d,p)*l*l<=16*n*tot
                        checks['prime restrictions']+=1
                for r in range(1,j+1):
                    for p in (2,3,5,7):
                        assert vp(comb(j,r),p)<=flog(n,p)
                        for idx in range(n):
                            count=sum(vp(int(x.q),p)>(1+flog(k,p))*r+flog(n,p)
                                      for x in co[idx,:])
                            assert count*r<n
                            checks['valuation tails']+=1

def test_root_counts():
    for _ in range(60):
        p=rng.choice([2,3,5])
        a=[rng.randrange(-64,65) for _ in range(rng.randrange(2,12))]
        if not a[-1]: a[-1]=1
        def size(c,h):
            b=shifted(a,c)
            vals={i:vp(int(x),p)+h*i for i,x in enumerate(b) if x}
            return max(i for i,w in vals.items() if w==min(vals.values()))
        for h in range(3):
            for c in range(p**h):
                assert size(c,h)>=sum(size(c+i*p**h,h+1) for i in range(p))
                checks['residue tree inequalities']+=1

def test_weights():
    for upper in range(2,14):
        for a,b,c in product(range(1,upper+1),repeat=3):
            den=[a,b,c]
            d=lcm(a,b,c)
            if d<=upper: continue
            while lcm(*den[:-1])>upper: den.pop()
            q=lcm(*den)
            assert q<=upper**2
            assert gcd(*(q//x for x in den))==1
            checks['common denominator reductions']+=1
    # Integer exponent gaps for the randomized low block and monic block.
    assert 1000200<501000*2
    assert 20000*72>1000200+5
    assert 2000000>1000200+41000+10
    assert 501000>2*41000
    assert 2000000>5*41000+10
    checks['exponent margins']+=5

if __name__=='__main__':
    test_jets()
    test_aliases()
    test_root_counts()
    test_weights()
    print(json.dumps(checks,indent=2,sort_keys=True))
