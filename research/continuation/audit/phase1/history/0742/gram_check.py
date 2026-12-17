"""Exact independent finite checks of the weighted affine detector and its applications.
Only Python's standard library is needed. All inequalities use integers and rationals.
"""
from fractions import Fraction as Q
from itertools import product
from random import Random
from math import comb
import json
if not __debug__:
    raise SystemExit("Please keep Python assertions enabled.")
def mean(x): return sum(x,Q(0))/len(x)
def qroot(a,q,bits=54):
    """Outward dyadic enclosure for a^(1/q)."""
    assert a>=0 and q>0
    d=1<<bits
    numerator=a.numerator*(d**q)
    den=a.denominator
    lo,hi=0,d
    while hi**q * den < numerator: lo,hi=hi,2*hi
    while lo+1<hi:
        mid=(lo+hi)//2
        if mid**q * den <= numerator: lo=mid
        else: hi=mid
    assert lo**q * den <= numerator <= hi**q * den
    return Q(lo,d),Q(hi,d)
def detector():
    rows=0
    for i,j in product(range(1,51),range(1,51)):
        t=Q(i,50); g=t*Q(j,50); M=1+t-g
        scale=4*t-g*g; b=g/scale; a=1-M*b
        assert 0<g<=t<=1 and 0<a<1 and b>0
        assert ((a-(1-t)*b)**2+4*a*b)*scale==4*t
        h2=scale/(4*t)
        assert 0<h2<1 and M-(1-g/2)**2==t*h2
        # Determinants of the two blocks in the proof are
        # M-(1-g/2)^2 - t*h^2 ± h*(M+1-t-2(1-g/2)).
        assert M+1-t-2*(1-g/2)==0
        rows+=1
    assert Q(2,1)**2/3 > Q(9,8)**2
    assert Q(199,100)>Q(1095,1000) and (Q(199,100)-Q(1095,1000))**2>Q(4,5)
    return rows

def weighted_trial(f,g,R,orders):
    n,m,d=len(f),len(g),len(f[0])
    U,V,W=range(n),range(m),range(d)
    R0=sum(map(sum,R))
    R=[[Q(a,R0) for a in row] for row in R]
    P=[sum(row) for row in R]
    C=[sum(R[i][j] for i in U) for j in V]
    assert min(P)>0 and min(C)>0
    F=[sum(P[i]*f[i][x] for i in U) for x in W]
    G=[sum(C[j]*g[j][x] for j in V) for x in W]
    A=mean([F[x]**2*G[x]**2 for x in W])
    if not A: return 0,0
    def s(f,G,i,j):return mean([G[x]**2*f[i][x]*f[j][x] for x in W])/A
    def c(i,j):return mean([F[x]*G[x]*f[i][x]*g[j][x] for x in W])/A
    t=1-sum(R[i][j]*c(i,j) for i in U for j in V)
    if t<=0: return 0,0
    assert t<=1
    h2=sum(R[i][j]**2/(P[i]*C[j]) for i in U for j in V)
    assert h2>1
    D=[(P[i]*P[j],s(f,G,i,j)) for i,j in product(U,U)]
    E=[(C[i]*C[j],s(g,F,i,j)) for i,j in product(V,V)]
    assert sum(p*x for p,x in D)==sum(p*x for p,x in E)==1
    # Cost of a pure row change with respect to an arbitrary reference column.
    cold=[Q(j+1,m*(m+1)//2) for j in V]
    density=max(R[i][j]/(P[i]*cold[j]) for i in U for j in V)
    assert h2<=density
    improved=0
    for q in orders:
        assert q%2==0 and q>=2
        Tq=max(sum(p*x**q for p,x in D),sum(p*x**q for p,x in E))
        lo,_=qroot(Tq,q)
        _,hi=qroot(h2**(-2),q)
        # Sufficient directed test, the factor h2 is the second moment,
        # not its square root. The tilted Holder factor is at most h2^(1/q).
        assert lo>=1+t or (1+t-lo)**2<=4*t*(1-hi)
        improved+=t*t > 4*t*(1-hi)
    return len(orders),improved

def families():
    rng=Random(128173)
    count=improved=nonempty=0
    for z in range(150):
        n,m,d=rng.randrange(2,6),rng.randrange(2,6),rng.randrange(2,8)
        f=[[rng.randrange(4) for x in range(d)] for i in range(n)]
        g=[[rng.randrange(4) for x in range(d)] for i in range(m)]
        R=[[rng.randrange(1,9) for j in range(m)] for i in range(n)]
        if z%3==0:
            m=n
            f=[[rng.randrange(2) for x in range(d)] for i in range(n)]
            g=[[1-a for a in row] for row in f]
            R=[[1+i if i==j else 0 for j in range(m)] for i in range(n)]
        c,b=weighted_trial(f,g,R,(2,4,8,12,20,32,64))
        nonempty+=int(c>0); count+=c; improved+=b
    assert improved>0 and nonempty>40
    return {"families_with_positive_deficit":nonempty,"moment_checks":count,"strict_gain_tests":improved}

def cyclic():
    count=0
    for n in [3,5,7,9]:
        for mask in range(1,1<<n):
            bits=[(mask>>i)&1 for i in range(n)]
            d=sum(bits)
            f=[Q(n*x,d) for x in bits]
            C=[mean([f[i]*f[(i+t)%n] for i in range(n)]) for t in range(n)]
            T=[mean([f[i]*f[(2*t-i)%n] for i in range(n)]) for t in range(n)]
            eta=1-mean([T[t]*f[t] for t in range(n)])
            if eta<=0: continue
            for q in [1,2,3,4,5,12]:
                val=mean([x**q for x in C])
                rhs=1+Q(d,n)*(sum(comb(q,i)*eta**i for i in range(2,q+1,2)))
                assert val>=rhs
                count+=1
    return count
if __name__=="__main__":
    print(json.dumps({"coefficient_tests":detector(),"hilbert_families":families(),
                      "one_axis_moment_tests":cyclic()},indent=2,sort_keys=True))
