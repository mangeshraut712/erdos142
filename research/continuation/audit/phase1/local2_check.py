#!/usr/bin/env python3
"""Exact block checks for INTEGER_LOCAL_2_AUDIT.md. No floating-point logs."""
from collections import defaultdict, Counter
from fractions import Fraction as F
from itertools import product
from random import Random
import json


def normalize(w):
    tot=sum(w.values()); assert tot>0
    return {i:F(x,tot) for i,x in w.items() if x}


def push(p,key):
    q=defaultdict(F)
    for z,v in p.items(): q[key(z)]+=v
    return dict(q)


def outer(p,q):
    return {(x,y):a*b for x,a in p.items() for y,b in q.items()}


def check(seed):
    rng=Random(seed)
    c=Counter()
    u=normalize({i:rng.randrange(2,9) for i in range(-2,4)})
    table=normalize({(i,j):rng.randrange(0,10) for i,j in product(range(-2,2),repeat=2)})
    px=push(table,lambda z:z[0]); py=push(table,lambda z:z[1])
    Q=push(table,sum); q=push(outer(px,u),sum)
    turn=lambda z:(z[0][0]+z[1],z[0][1])
    full=push(outer(table,u),turn)
    assert push(full,lambda z:z[0])==q
    assert push(full,lambda z:z[1])==py
    assert push(outer(outer(px,py),u),turn)==outer(q,py)
    c['marginals']+=3
    for D,cap,b in product((F(1),F(1,4),F(3,16)),(F(1),F(1,4),F(1,6)),(F(1,30),F(1,12),F(1,7))):
        pi={(i,j):w for (i,j),w in table.items() if Q[i+j]<=D}
        assert 1-sum(pi.values())<=sum(x*x for x in Q.values())/D
        t={i:min(x,cap) for i,x in u.items()}
        k=push(outer(pi,t),turn)
        R={(v,y):x for (v,y),x in k.items() if q[v]>=b}
        assert 1-sum(R.values())<=1-sum(pi.values())+1-sum(t.values())+sum(x for x in q.values() if x<b)
        for (v,y),x in R.items():
            assert x<=full[v,y] and x<=py[y]*cap<=q[v]*py[y]*cap/b
            c['pointwise_comparisons']+=1
        c['two_tail_mass_bounds']+=1
    return c


c=Counter()
for s in range(24,3001):
    m=s//6
    for pairs in (2,3):
        assert 4*(s-2*pairs-m*pairs)>=s
        assert 3*(m-2*(m//3))>=m
        c['allocations']+=1
    if s>=36:
        assert 36*(m//3)>=s
        c['power_lengths']+=1
for i in range(36): c.update(check(i))
print(json.dumps(c,indent=2,sort_keys=True))

