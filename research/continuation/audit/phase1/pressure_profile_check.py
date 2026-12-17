#!/usr/bin/env python3
"""Integer supplements to the projection and pressure comparisons."""
import json
from collections import Counter
from fractions import Fraction as F
from math import ceil
from first_contact_check import aps, runs, sites
if not __debug__:
    raise RuntimeError("Assertions required")
s=Counter()
def low_digits():
    for k in (3,4,5):
        for n in range(1,10):
            for t in [F(1),F(3,2),F(5,3),F(4),F(6)]:
                p=runs[k,n]
                j=max(range(n+1),key=lambda i:t*i-p['edges'][i])
                B=sites(p['witness_masks'][j])
                E=aps(B,k)
                assert len(E)==p['edges'][j]
                for q in range(1,10):
                    a=runs[k,q]
                    A=sites(a['witness_masks'][a['r']])
                    Z={b+2*n*x for x in A for b in B}
                    edges=set(aps(Z,k))
                    expected={frozenset(y+2*n*x for y in e) for x in A for e in E}
                    assert edges==expected and len(Z)==len(A)*len(B) and max(Z)<(2*q-1)*n
                    assert t*len(Z)-len(edges)==len(A)*(t*len(B)-len(E))
                    s['low_products']+=1
                    s['product_edges']+=len(edges)
                D=len({x+y for x in B for y in B})
                assert 27*D>2*n
                s['optimizer_sumsets']+=1
def priority():
    for m in range(1,501):
        for D in [2*m-1,2*m,m*m,10**6]:
            bins=9*D//2
            assert 2*(4*(D-1)+m-1)<2*bins
            assert 20*(4*(D-1)+m-1)<=18*(5*D)
            s['priority_losses']+=1
def compare():
    for k in (3,4,5):
      for n in range(1,27):
        p=runs[k,n]['edges']
        for a in range(1,28):
            T=F(a,2)
            j=max(range(n+1),key=lambda i:T*i-p[i])
            c=T*j-p[j]
            assert 0<c<=T*j<=F(k,k-1)*c
            for u in [F(2),F(5,2),F(6),F(23,4)]:
                c1=max(T*i-F(p[i],u) for i in range(n+1))
                assert (1-1/u)*p[j]<=c1-c
                s['scale_comparisons']+=1
            for m,D in enumerate(p,0):
                if m==0: continue
                size=ceil(1+2*k*D/(T*m))
                assert F(D,m)/(4*size*T)<=F(1,2)
                s['average_degree_thresholds']+=1
if __name__=='__main__':
    low_digits()
    priority()
    compare()
    print(json.dumps(dict(status="passed",**s),indent=2,sort_keys=True))
