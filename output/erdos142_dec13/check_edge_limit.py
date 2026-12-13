"""Independent small checks of the construction in edge_limit.tex."""
from fractions import Fraction as Q
from itertools import product
from math import gcd
from random import Random

if not __debug__:
    raise RuntimeError("Assertions are required")

def labels():
    n = 0
    for r in list(range(101,1202,2))+[5**k for k in range(5,9)]:
        S = {x for x in range(r) if 20*x >= r and 50*x < 3*r}
        J = {x for x in range(r) if 25*x >= 7*r and 25*x < 12*r}
        T = {(2*x)%r for x in S}
        occ = {0}|S|T|J
        assert len(occ) == 1+2*len(S)+len(J)
        assert {a for a in occ if 2*a%r in occ} == S|{0}
        n+=len(S)
    return n

def digits(v,u,n):
    return [(v//(u**i))%u for i in range(n)]

def exact_edges():
    comparisons=direct=0
    for u,n in ((5,2),(5,3),(7,2),(9,2),(11,2)):
        w = u**n
        profile=[digits(i,u,n) for i in range(w)]
        E = {i for i in range(w) if set(profile[i]).isdisjoint((0,1,u-1))}
        assert len(E)==(u-3)**n
        for a,b in product(range(w),repeat=2):
            a2b = profile[(2*a-b)%w]
            for i in range(n):
                if profile[a][i]==0 and profile[b][i]==0:
                    assert a2b[i] in (u-1,0,1)
                comparisons+=1
        # For every h,y set z to parametrize the edge at t=0.
        for h,y in product(range(w),repeat=2):
            for e in E:
                z = (y+e)*pow(2,-1,w)%w
                assert (2*z-y)%w in E
                s,t=profile[(2*h+y)%w],profile[(h+z)%w]
                for i in range(n):
                    assert s[i] or t[i]
                direct+=1
    return comparisons,direct

def prior(raw):
    return [Q(x,sum(raw)) for x in raw]

def conditionals(P,u,base):
    labels=[[Q(0)]*u for _ in range(base)]
    for i,p in enumerate(P):
        labels[i%base][i//base%u]+=p
    tv=Q(0)
    for masses in labels:
        t=sum(masses)
        tv+=sum(abs(z-t/u) for z in masses)/2
    return labels,tv

def chain():
    nchecks=0
    rng=Random(142608)
    for u,n in ((5,2),(7,2),(3,3),(5,3)):
        assert gcd(u,2)==1
        w=u**n
        for j in range(7):
            P,C=[prior([rng.randrange(2+j) for _ in range(w)]) for _ in range(2)]
            for i in range(n):
                base=u**i
                pc,dP=conditionals(P,u,base)
                cc,dC=conditionals(C,u,base)
                # Compute from full addition in the cyclic group.
                total=Q(0)
                for h in range(w):
                    a=sum(P[y] for y in range(w) if (2*h+y)//base%u==0)
                    b=sum(C[z] for z in range(w) if (h+z)//base%u==0)
                    total+=a*b
                assert total/w >= (1-2*dP-2*dC)/u**2
                via=Q(0)
                # Rebuild exactly by exposing low prefixes and the new digit.
                for h,y,z in product(range(base),repeat=3):
                    c1=(2*h+y)//base
                    c2=(h+z)//base
                    via+=sum(pc[y][(-2*t-c1)%u]*cc[z][(-t-c2)%u] for t in range(u))
                assert via/(base*u)==total/w
                nchecks+=1
    return nchecks

def fourier():
    # Frequency bound for a seven-site difference set, after restrictions.
    support={0,1,3}
    assert sorted((x-y)%7 for x,y in product(support,repeat=2) if x!=y)==list(range(1,7))
    # Normalized nontrivial Fourier coefficient squared equals 2/9.
    checked=0
    for numbers in product(range(3),repeat=7):
        P=[Q(x,14) for x in numbers]  # subprobability
        if not sum(P): continue
        R=[sum(P[y]*Q(7,3) for y in range(7) if (y+x)%7 in support) for x in range(7)]
        assert sum((v-sum(P))**2 for v in R)/7==Q(2,9)*(7*sum(x*x for x in P)-sum(P)**2)
        checked+=1
    return checked

if __name__=="__main__":
    print("Labels",labels())
    print("Digit comparisons and lifted edge pairs",exact_edges())
    print("Conditional prefix averages",chain())
    print("Subprobability Fourier checks",fourier())
