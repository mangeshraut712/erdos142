#!/usr/bin/env python3
"""Exact checks for conditional entropy, positive rows and simultaneous rank."""
from math import prod,lcm,gcd
from collections import Counter,defaultdict
from itertools import combinations,product
from fractions import Fraction as F
from shannon_check import conv,reverse,den,entropy_power
def det(A):
    if not A: return 1
    return sum((-1)**i*x*det([r[:i]+r[i+1:] for r in A[1:]]) for i,x in enumerate(A[0]))
import json

def small(n,i):
    a=[F(0)]*n
    a[i%n]+=F(1,3)
    a[(i+i//n+1)%n]+=F(2,3)
    return a

def powlaw(q,D):
    return entropy_power(q.values(),D)

def add(Q,v,p,n):
    R=defaultdict(F)
    for z,w in Q.items():
        for x,t in enumerate(p):
            if t: R[tuple((a+x*b)%n for a,b in zip(z,v))]+=t*w
    return R

def axis(n,s,j):
    q=small(n,j)
    R={tuple([x if i==j else 0 for i in range(s)]):w
       for x,w in enumerate(q) if w}
    return R

def checkfiber():
    c=Counter()
    for n,s,seed in product((2,3,4,5),range(1,4),range(3)):
        u=[F(1,n)]*n
        p=small(n,seed)
        Q=axis(n,s,0)
        for i in range(1,s):
            Q=add(Q,tuple([1]*(i+1)+[0]*(s-i-1)),small(n,seed+i),n)
        for v in product(range(2),repeat=s):
            if not any(v): continue
            j=v.index(1)
            fibers=defaultdict(lambda:[F(0)]*n)
            for z,w in Q.items():
                fibers[tuple((a-z[j]*b)%n for a,b in zip(z,v))][z[j]]+=w
            D=n*3*den(Q.values())
            U=add(Q,v,u,n);A=add(Q,v,p,n);B=add(Q,v,reverse(p),n)
            # exp(D*(D(A)+D(B)-D(Q)-D(U))) = exp(weighted scalar analogue).
            lhs=powlaw(Q,D)*powlaw(U,D)/(powlaw(A,D)*powlaw(B,D))
            rhs=F(1)
            for weights in fibers.values():
                w=sum(weights)
                q=[x/w for x in weights]
                e=D*w
                assert e.denominator==1
                e=int(e)
                rhs*=F(n)**e*entropy_power(q,e)/(
                     entropy_power(conv(q,p),e)*entropy_power(conv(q,reverse(p)),e))
                c["fiber_slices"]+=1
            assert lhs==rhs
            c["chain_rules"]+=1
    return c

def checkrows():
    c=Counter()
    for n,s in product((3,4,5),range(1,4)):
        # n here is group order, s is number of differences.
        nn=3
        laws=[small(n,j) for j in range(1+s+nn)]
        D=3**len(laws)
        full=[F(int(i==0)) for i in range(n)]
        for p in laws: full=conv(full,p)
        for seed in range(2):
            v=[[(j*i+j+seed+i//2)%2 for j in range(1,s+1)] for i in range(nn)]
            for eps in product((-1,1),repeat=nn):
                joint=defaultdict(F);base=defaultdict(F);pro=defaultdict(F)
                rows=[defaultdict(F) for _ in range(s+1)]
                for atom in product(*[[(i,w) for i,w in enumerate(p) if w] for p in laws]):
                    xs=[i for i,w in atom]; mu=prod(w for i,w in atom)
                    C=xs[0];Z=xs[1:s+1];X=xs[s+1:]
                    r0=(C+sum(x for x,e in zip(X,eps) if e<0))%n
                    r=(r0,)+tuple((C+z+sum(x*(a[j] if e>0 else 1-a[j])
                                  for x,a,e in zip(X,v,eps)))%n for j,z in enumerate(Z))
                    y=tuple((r[j+1]-r0)%n for j in range(s))
                    assert y==tuple((z+sum(x*a[j]*e for x,a,e in zip(X,v,eps)))%n
                                   for j,z in enumerate(Z))
                    joint[r]+=mu; pro[y]+=mu; base[C]+=mu
                    for row,t in zip(rows,r): row[t]+=mu
                    c["atom_identities"]+=1
                vals=[powlaw(row,D) for row in rows]
                assert max(vals)<=entropy_power(full,D)
                assert powlaw(base,D)*powlaw(pro,D)<=powlaw(joint,D)<=prod(vals)
                c["joint_entropies"]+=1
    return c

def checkrank():
    c=Counter()
    for s in range(1,5):
        binary=list(product((0,1),repeat=s))
        for p in (2,3,5,7):
            for a in product(range(p),repeat=s):
                if not any(a): continue
                z=sum(sum(x*y for x,y in zip(a,b))%p==0 for b in binary)
                assert 2*z<=2**s
                c["binary_hyperplanes"]+=1
        if s>3: continue
        for cols in combinations(binary,s+1):
            ds=[int(det([list(row) for row in A])) for A in combinations(cols,s)]
            for n in (2,3,4,6,8,9,12):
                # Direct generation by adjoining one column at a time.
                span={(0,)*s}
                for b in cols:
                    span={tuple((x+t*y)%n for x,y in zip(a,b)) for a in span for t in range(n)}
                assert (len(span)==n**s)==(gcd(n,*ds)==1)
                c["composite_spans"]+=1
    for s in range(1,1001):
        assert 2**s*F(7,8)**(16*s)<=F(1,4)**s
        assert (1+s*s)*F(1,4)**s<=16*F(1,3)**s
        c["rank_bounds"]+=1
    return c

if __name__=="__main__":
    print(json.dumps(dict(status="passed",**(checkfiber()+checkrows()+checkrank())),indent=2))
