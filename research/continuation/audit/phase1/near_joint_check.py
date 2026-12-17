#!/usr/bin/env python3
"""Exact checks of role and coloring identities in near_joint.tex."""
from collections import Counter
from itertools import product, permutations
from math import prod
import json
if not __debug__:raise RuntimeError('Assertions required')
s=Counter()
def roles():
    for p in [5,7,11,13]:
        for a,b,c in product(range(p),repeat=3):
            P1=(b,a,c)
            P2=(a,b,c)
            Q1=(b,c,a)
            Q2=(c,b,a)
            z=a-2*b+c
            assert tuple(i+j for i,j in zip(P1,Q1))==(2*b,2*b+z,2*b+z)
            assert tuple(i+j for i,j in zip(P2,Q2))==(2*b+z,2*b,2*b+z)
            h=a+b-c;u=c-a;v=c-b
            assert (h+v,h+u,h+u+v)==(a,b,c)
            s['role_triples']+=1
def words():
    for k in range(3,13):
        for u in product([0,1],repeat=k):
            if len(set(u))==1: continue
            D=[x-2*y+z for x,y,z in zip(u,u[1:],u[2:])]
            assert any(x in [-2,-1,1,2] for x in D)
            s['binary_words']+=1
def families(n):
    F=[]
    for d in range(1,n//4+1):
        for a,b,c in permutations(range(n),3):
            if a-2*b+c!=d: continue
            x,y,z=sorted((a,b,c))
            if x+z==2*y:continue
            F.append(frozenset([a,b,c,n+d-1]))
    F=list(set(F))
    D=n//4
    total=2**(n+D)
    dmax=max(sum(x in e for e in F) for x in range(n+D))
    num=sum(e.isdisjoint(f) for e,f in product(F,repeat=2))
    f=[sum(n+d in e for e in F) for d in range(D)]
    masks=[sum(1<<i for i in e) for e in F]
    pooled,sq,ret,plain=0,0,0,0
    for m in range(total):
        a=[0]*D;b=[0]*D
        for e in masks:
            j=e.bit_length()-n-1
            if e&m==0: a[j]+=1
            if e&m==e: b[j]+=1
        u,v=sum(a),sum(b)
        plain+=u*v;pooled+=u;sq+=u*u
        ret+=sum(i for i,l in zip(a,f) if i*16>=l)*sum(i for i,l in zip(b,f) if i*16>=l)
        s['label_colorings']+=1
    assert pooled*16==total*len(F)
    assert sq*total-pooled**2<=total**2*4*dmax*len(F)
    assert ret<=plain and plain*256==total*num
    s['row_pairs']+=len(F)**2
if __name__=='__main__':
    roles()
    words()
    for n in [8,9,10,11]:families(n)
    print(json.dumps(dict(status='passed',**s),indent=2,sort_keys=True))
