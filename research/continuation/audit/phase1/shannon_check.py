#!/usr/bin/env python3
"""Exact finite checks for SHANNON.tex, with logs compared as rational products."""
from fractions import Fraction as F
from itertools import product, combinations
from math import lcm, prod
from collections import Counter
from predictive_check import normalize
import json

def reverse(p):
    return p[:1]+p[:0:-1]

def conv(p,q):
    n=len(p); assert n==len(q)
    return [sum(x*q[(j-i)%n] for i,x in enumerate(p)) for j in range(n)]

def den(a):
    return lcm(*[x.denominator for x in a])

def exponent(x,D):
    y=x*D
    assert y.denominator==1
    return int(y)

def entropy_power(p,D):
    # exp(D H(p))
    return prod(x**(-exponent(x,D)) for x in p if x)

def law(n,seed):
    return normalize(((j+seed)**2+j*(1+seed)+1)%5 for j in range(n))

def expand(p):
    n=len(p);I=[j for j,x in enumerate(p) if x]
    ratio=F(0);r=0
    for a in range(1,len(I)+1):
        for S in combinations(I,a):
            v=sum(p[i] for i in S)
            m=len({(x+y)%n for x in S for y in S})
            ratio=max(ratio,n*v**2/m)
            r+=1
    return ratio,r

def geometric():
    c=Counter()
    for n,i,j in product(range(3,9),range(3),range(3)):
        p,q=law(n,i),law(n,j+1);a=conv(p,q);b=conv(p,reverse(q))
        g=conv(a,b); l=den(q)
        S=[x for x,w in enumerate(p) if w]
        ratio,num=expand(p)
        c["support_sets"]+=num
        # exp(l(2F(x)+H(q)+log n))
        level={x:prod((n*a[(x+z)%n]*b[(x-z)%n]/w)**exponent(w,l)
                   for z,w in enumerate(q) if w) for x in S}
        for x,y in product(S,repeat=2):
            target=g[(x+y)%n]
            val=prod((a[(x+z)%n]*b[(y-z)%n]/w)**exponent(w,l)
                     for z,w in enumerate(q) if w)
            assert val<=target**l
            assert level[x]*level[y]<=(target*n)**(2*l)
            c["jensen_pairs"]+=1
        for u in set(level.values()):
            T=[x for x in S if level[x]>=u]
            w=sum(p[x] for x in T)
            d=len({(x+y)%n for x in T for y in T})
            assert u<=F(n,d)**l
            assert u*w**(2*l)<=ratio**l
            c["level_sets"]+=1
        # exp(2 E_p F + H(q) + log n) <= exp(log ratio+2).
        D=l*den(p)
        moment=prod(level[x]**exponent(p[x],den(p)) for x in S)
        assert moment==n**D*entropy_power(q,D)/(entropy_power(a,D)*entropy_power(b,D))
        assert moment<=(8*ratio)**D
        c["mean_deficits"]+=1
    return c

def triangles():
    c=Counter()
    for n,i,j,k in product((3,4,5),range(3),range(3),range(3)):
        a,b,p=law(n,i),law(n,j+1),law(n,k+3)
        ab=conv(a,b);bp=conv(b,p);aminusp=conv(a,reverse(p));ap=conv(a,p)
        D=den(a)*den(b)*den(p)
        assert entropy_power(aminusp,D)*entropy_power(b,D)<=(
            entropy_power(ab,D)*entropy_power(bp,D))
        assert entropy_power(ap,D)>=entropy_power(a,D)
        c["entropy_triangles"]+=1
    return c

def sequences():
    c=Counter()
    for m in list(range(8,180))+[220,512,1001,2048,4096,8191,16384]:
        z=[0]+[1]*m
        for j in range((m-1)//2,0,-1):
            z[j]=z[j+1]+F(z[2*j+1],2)
        counts=[0]+[1]*m
        for a in range(1,m.bit_length()-2):
            # Counts after a successive choices starting at lower bound i.
            nxt=[0]*(m+1)
            for i in range((m-1)//2,0,-1):
                nxt[i]=nxt[i+1]+counts[2*i+1]
            counts=nxt
            low=F(m,2*a)**a/F(2)**(a*(a+1)//2)
            assert counts[1]>=low
            assert z[1]>=F(counts[1],2**a)
            assert z[1]*2**(a*(a+1)//2)*F(4*a,m)**a>=1
            c['sequence_bounds']+=1
        c['monotone_envelopes']+=1
    return c

def tv():
    c=Counter()
    for n,i,j,k in product((5,7,11),range(3),range(3),range(3)):
        u=[F(1,n)]*n
        p,q,r=[law(n,s) for s in (i,j+1,k+3)]
        diff=lambda p:[x-y for x,y in zip(p,u)]
        norm=lambda p:sum(map(abs,p))
        joint=conv(conv(p,q),r)
        assert diff(joint)==conv(conv(diff(p),diff(q)),diff(r))
        assert norm(diff(joint))<=prod(norm(diff(t)) for t in (p,q,r))
        c['tv_products']+=1
    return c

if __name__=='__main__':
    print(json.dumps(dict(status='passed',**(geometric()+triangles()+sequences()+tv())),indent=2))

