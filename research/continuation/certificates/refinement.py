#!/usr/bin/env python3
"""Weighted cuts, arithmetic step tests and explicit dyadic bracket constants.
The small nontrivial rank cases use test orders k-1 and k.  The actual theorem's
q can be astronomical.  Its definition is checked with unrestricted integers.
"""
from local_cuts import aps, Instance, sites, subsets
from math import isqrt, comb
from fractions import Fraction as F
from collections import Counter
from functools import lru_cache
import json

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")
C=Counter()
witness={}

def submasks(m):
    v=m
    while True:
        yield v
        if not v:return
        v=(v-1)&m

def cut_case(data,w,t):
    n=data.n; k=data.k; U=data.full
    r=data.rank[U]
    scores=[sum((w[x] for x in sites(y)),F(0)) for y in range(U+1)]
    if scores[U]<=r:return
    assert all(scores[s]<=data.rank[s] for s in subsets(U,t))
    eta=scores[U]/r-1; a=eta/2
    W=max(range(U+1),key=lambda v:(scores[v]-(1+a)*data.rank[v],-v.bit_count()))
    assert scores[W]>=scores[U]-(1+a)*r>0 and W.bit_count()>t
    assert all(w[x]>0 for x in sites(W))
    assert all(scores[v]-(1+a)*data.rank[v]<scores[W]-(1+a)*data.rank[W]
               for v in submasks(W) if v!=W)
    C["critical_examples"]+=1
    for S in subsets(W,t):
        crossing=tuple(e for e in data.edges if (e&W)==e and S&e and e&(W^S))
        @lru_cache(None)
        def cover(edges,outer):
            if not edges:return F(0)
            return min((w[x] if outer else F(1))+
                       cover(tuple(e for e in edges if not e&x),outer)
                       for x in sites(edges[0]&(~S if outer else W)))
        m,ends=data.cut(W,S)
        assert cover(crossing,True)>a*data.rank[S]>=a*scores[S]
        assert k*m>=cover(crossing,False)>a*data.rank[S]/(1+a)
        if scores[ends&~S]<=a*data.rank[S]:
            assert any(not e&(ends&~S) for e in crossing)
            C["outside_endpoints_failures"]+=1
            if not witness:
                witness.update(n=n,k=k,t=t,eta=str(eta),a=str(a),W=W,S=S,ends=ends,
                    weights=[str(w[x]) for x in sites(U)],crossing=crossing,
                    outside_weight=str(scores[ends&~S]),bound=str(a*data.rank[S]))
        C["weighted_cuts"]+=1
    H=0; gain=F(1)
    while gain<t+1:H+=1;gain*=1+a
    center=max(sites(W),key=w.__getitem__)
    ball=center
    for _ in range(H):
        if ball.bit_count()>t:break
        old=ball
        for edge in data.edges:
            if edge&W==edge and edge&old:ball|=edge
        assert scores[ball]>(1+a)*scores[old]
        C["weighted_expansions"]+=1
    assert ball.bit_count()>t
    def step(e):
        uv=sorted(sites(e));return uv[1].bit_length()-uv[0].bit_length()
    def match(edges):
        allsites=0
        for e in edges:
            if not e&allsites:allsites|=e
        return allsites.bit_count()//k
    step_masks=sum({1<<(step(e)-1) for e in data.edges})
    for D in submasks(step_masks):
        action={0}
        for d in sites(D):
            action.update(j*d.bit_length() for j in range(1-k,k))
        span={0}
        for _ in range(H):
            span={a+b for a in span for b in action}
            if len(span)>t:break
        comp={x:x for x in sites(U)}
        out=[]
        for e in data.edges:
            if not D&(1<<(step(e)-1)):
                out.append(e)
                continue
            v=0
            for x in sites(e):v|=comp[x]
            for x in sites(v):comp[x]=v
        if max(v.bit_count() for v in comp.values())<=t or len(span)<=t:
            assert match(out)>eta*r/(4*k)
            C["step_matchings"]+=1
    for denom in range(2,n+2):
        for j in range(1,denom):
            phi=[i*j%denom for i in range(n)]
            for L in (2,3,4,5):
                if max(sum((y-x)%denom*L<denom for y in phi) for x in phi)>t:
                    continue
                eps=eta/(8*(1+eta)*(k-1)*L)
                def far(e):
                    a=step(e)*j%denom
                    return min(a,denom-a)>=eps*denom
                assert match(e for e in data.edges if far(e))>eta*r/(4*k)
                C["arc_matchings"]+=1

def small_examples():
    for n in range(5,13):
        for k in range(3, min(6,n)+1):
            data=Instance(n,k,aps(n,k))
            if data.rank[data.full]<n:
                cut_case(data,{x:F(1) for x in sites(data.full)},k-1)
            for mark in [0,1,1<<(n//2)]:
                ww={x:F(k-1,k) if not mark else
                    (F(1) if x==mark else F(k-2,k-1)) for x in sites(data.full)}
                cut_case(data,ww,k)
            # Model refinement at tangible sizes. Restricting a layer to any
            # arithmetic subprogression preserves or reduces its maximum degree.
            for d in (1,2,3):
                E=data.full
                layers=[]
                while E:
                    deg={x:0 for x in sites(E)}
                    for e in data.edges:
                        if e&E!=e:continue
                        if all(deg[x]<d for x in sites(e)):
                            for x in sites(e):deg[x]+=1
                    B=sum(x for x in sites(E) if deg[x]<d)
                    if not B:break
                    assert all(sum(e&B==e and bool(e&x) for e in data.edges)<d for x in sites(B))
                    layers.append(B);E^=B
                assert sum(layers)+E==data.full
                for m in range(2,n+1):
                    rel=aps(m,k)
                    for s in range(1,(n-1)//(m-1)+1):
                        for u in range(n-(m-1)*s):
                            I=sum(1<<(u+j*s) for j in range(m))
                            def pull(v):
                                return sum(1<<j for j in range(m) if v&(1<<(u+j*s)))
                            assert set(pull(e) for e in data.edges if e&I==e)==set(rel)
                            for B in layers:
                                image=pull(B)
                                assert image.bit_count()==(B&I).bit_count()
                                assert all(sum(e&image==e and bool(e&x) for e in rel)<d for x in sites(image))
                                C["layer_restrictions"]+=1

def ceil_log(n):
    return (n-1).bit_length()

def majorant(u):
    v=ceil_log(8*(u+1))
    root=1+isqrt(v-1)
    assert (root-1)**2<v<=root**2
    return 8<<(16*root)

def constants(k,g):
    p=4*k*comb(k,2)*32*(16*k)**k
    D=(p*g)**(k-1)
    B=majorant(D)
    J=ceil_log(4*(g+1)*B)
    factor=2*(g+1)*J*B
    assert 2*(g+1)*B <= 3*4**(J-1)
    assert (1<<J)>=4*(g+1)*B>(1<<(J-1))
    v=max(3,ceil_log(factor))
    while 1<<v<factor*majorant(1<<v):v+=1
    assert 1<<v>=factor*majorant(1<<v)
    # All less than factor fail. Check the entire uncertain range, including jumps.
    assert all(1<<j<factor*majorant(1<<j) for j in range(max(3,ceil_log(factor)),v))
    C["explicit_constants"]+=1
    return [k,g,ceil_log(D),J,v]

if __name__=="__main__":
    small_examples()
    rows=[]
    for k in (3,4,5,6,7,8,12,20,32,64,128,256):
        for g in (2,3,7,8,9,16,81,10000,1<<64,1<<128):
            rows.append(constants(k,g))
    print(json.dumps(dict(checks=dict(C),invalid_strengthening=witness,columns=["k","g","ceil_log2_D","layers","log2_q"],
                      selected=[row for row in rows if row[1] in [2,10000]]),indent=2,sort_keys=True))

