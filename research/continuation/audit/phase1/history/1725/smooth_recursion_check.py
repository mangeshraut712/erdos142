"""Finite arithmetic for SMOOTH_RECURSION.tex. No nonstandard imports."""
from fractions import Fraction as F
from math import gcd
from collections import Counter
import json


def cascades():
    count=0
    for j in range(1,301):
        a=F(1,4**j)
        assert a-F(1,4**(j-1))==-3*a
        assert sum(3*F(1,4**(i+1)) for i in range(j))==1-a
        count+=1
    return count


def controls():
    count=0
    for ratio in range(1,13):
        for M in range(1,18):
            for beta in range(1,28):
                c=F(1,ratio)
                f=F(beta,3)
                G=F(beta+1,5)
                d=F(1+ratio,5)
                R=F(M+1,2)
                L=G**4*R/(f*d)
                Y=1002*c*G
                s=c*f/(2*M)
                assert Y**4*R/s==2*1002**4*c**3*M*L*d
                count+=1
    return count


def dilations():
    counts=Counter()
    q=11
    for p in (3,5,7,11,13):
        for b in (1,2,3,4,5,6,8,9,10,12,16,18,24,25,27):
            h=10*b*q+1
            for x in range(-q,q+1):
                targets=[t for t in range(-q,q+1) if (t-x)%p==0]
                # Divide positions in the CRT host only after multiplying shifts.
                shifts=list(range(min(p,q)))
                vals=[(t+b*s)%h for t in targets for s in shifts]
                if gcd(b,p)==1:
                    assert len(vals)==len(set(vals))
                    counts['cases']+=1
                    counts['images']+=len(vals)
                elif len(vals)!=len(set(vals)):
                    counts['counterexamples_without_coprimality']+=1
    assert counts['counterexamples_without_coprimality']
    return counts


def transition():
    # Work in logarithmic coordinates. z=exp(u), c=exp(-v), Y=exp(w).
    # These inequalities include the cutoff transition where w need not
    # be comparable to u by an absolute ratio independent of c.
    n=0
    for u in range(16,200):
        for v in range(1,31):
            bound=F(1,16*(1+v))
            if u>=16*v:
                low=F(u,4)-F(u,16)-v
                assert low>=F(u,8)
            else:
                low=F(1)
            assert low>=u*bound
            n+=1
    return n


if __name__=='__main__':
    print(json.dumps({f.__name__:f() for f in (cascades,controls,dilations,transition)},
                     sort_keys=True,indent=2))
