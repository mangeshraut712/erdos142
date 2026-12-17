#!/usr/bin/env python3
"""Independent finite review of the first-contact criterion. Integer and rational only."""
import json
from collections import Counter
from fractions import Fraction as R
from itertools import combinations, product
from math import comb, prod, ceil
from pathlib import Path
from threshold_check import ln
if not __debug__:
    raise ValueError("Use ordinary Python with assertions enabled")
base=Path(__file__).resolve().parent
runs={(r['k'],r['N']):r for r in json.loads(
    (base/'../../certificates/interval_profile.json').read_text())['runs']}
stats=Counter()

def sites(z):
    return {i for i in range(z.bit_length()) if (z>>i)&1}

def aps(B,k):
    return [frozenset(range(a,a+(c-a)+1,(c-a)//(k-1)))
            for a,c in combinations(sorted(B),2)
            if (c-a)%(k-1)==0 and all(a+j*((c-a)//(k-1)) in B for j in range(1,k-1))]

def compare():
    seen=set()
    for row in (base/'first_contact_bits.txt').read_text().splitlines():
        k,n,*p=map(int,row.split())
        ref=runs[k,n]
        assert p==ref['edges'] and len(p)==n+1
        seen.add((k,n))
        for j,(z,u) in enumerate(zip(ref['witness_masks'],p)):
            B=sites(z)
            assert B<=set(range(n)) and len(B)==j and len(aps(B,k))==u
            stats['exact_cardinalities']+=1
        assert ref['r']==max(j for j,q in enumerate(p) if q==0)
        assert 2**(ref['b']-1)<2*n<=2**ref['b'] and ref['G']==ref['b']**(4*(k-1))
    assert seen==set(runs)==set(product([3,4,5],range(1,27)))
    witness={x-1 for x in (1,2,3,4,5,7,8,9,10,18,19,20,21,23,24,25,26)}
    assert len(witness)==17 and len(aps(witness,3))==23
    assert runs[3,26]['G']*11==18475776

def contact():
    # For k=3, N=26 and delta=1/32 the actual first contact occurs in (3.1,3.3).
    r=11
    p=runs[3,26]['edges']
    delta=R(1,32)
    assert max(m-R(e,3) for m,e in enumerate(p))<r*(1+delta)
    for t in [3,4]:
        assert max(m-R(e,t) for m,e in enumerate(p))==14-R(8,t)
    # Hence C_t=14-8/t throughout [3,4] by linearity in 1/t.
    # Its gap derivative there is (8 - delta*r*t/A(t))/t^2 >0.
    assert 8>delta*r*4
    bounds=[]
    for t in [R(31,10),R(33,10)]:
        a,b=ln(t)
        lo=ln(1+a)[0]
        hi=ln(1+b)[1]
        wlo,whi=2-1/(1+lo),2-1/(1+hi)
        q=14-8/t
        bounds.append((q-r*(1+delta*whi), q-r*(1+delta*wlo)))
    assert bounds[0][1]<0 and bounds[1][0]>0
    B=sites(runs[3,26]['witness_masks'][14])
    E=aps(B,3)
    assert max(sum(x in e for e in E) for x in B)<=3
    assert min(len(aps(B|{x},3))-8 for x in set(range(26))-B)>=4
    stats['transcendental_contacts']=1

def exchange():
    for k in [3,4,5]:
      for n in range(k,11):
        U=set(range(n))
        r=runs[k,n]
        p=r['edges']
        for t in map(R,['3/2','2','7/3','3','4','5','7']):
            m=max(range(n+1),key=lambda j:t*j-p[j])
            B=sites(r['witness_masks'][m])
            E=aps(B,k)
            degree={x:sum(x in e for e in E) for x in B}
            assert all(d<t for d in degree.values())
            assert all(len(aps(B|{x},k))-len(E)>=t for x in U-B)
            w={x:1-R(d,k)/t for x,d in degree.items()}
            assert sum(w.values())==len(B)-len(E)/t
            stats['degree_tests']+=n
            for z in range(1<<n):
                Y=sites(z)
                S=B-Y
                X=Y-B
                e0=len(aps(B-S,k))
                assert len(aps(Y,k))-e0>=t*(len(X)-len(S))+len(E)-e0
                stats['exchanges']+=1
                if Y<=B:
                    assert len(Y)-e0/t>=sum(w[x] for x in Y)
                    stats['shares']+=1

def projection():
    # u=a/Q and v=b/Q. Count exact finite examples. The written proof uses a continuous law.
    for n,k,t in [(7,3,3),(8,3,5),(8,4,3),(9,5,4)]:
        r=runs[k,n]
        m=max(range(n+1),key=lambda j:t*j-r['edges'][j])
        B=sites(r['witness_masks'][m])
        E=aps(B,k)
        w={x:k*t-sum(x in e for e in E) for x in B}
        D=len({x+y for x in B for y in B})
        s=5*D
        Q=107
        best=0
        for a,b in product(range(Q),repeat=2):
            bins={x:s*((a*x+b)%Q)//Q for x in B}
            sums={x+y for x in B for y in B}
            image={}
            for y in B:
                wy=(s*((a*y+b)%Q))%Q
                bad=any((s*a*(v-2*y)+2*wy)%(s*Q)<2*Q for v in sums if v!=2*y)
                if not bad:
                    image.setdefault(bins[y],y)
            lifts=[frozenset(image[x] for x in e) for e in aps(set(image),k)]
            assert len(set(lifts))==len(lifts) and set(lifts)<=set(E)
            stats['projection_maps']+=1
            stats['lifted_edges']+=len(lifts)
            best=max(best,sum(w[y] for y in image.values()))
        assert best*5>=2*sum(w.values())

def rounds():
    for k in range(3,11):
        c=comb(k,2)**2
        for x in range(5,4000):
            t=R(x,4)
            q=ceil(k*t/(2*c))
            for E in [ceil(2*k*t),ceil(98*k*t)+1,10**8+1]:
                M=ceil(E/(2*k*t))
                assert (q-1)*c*M*2<=E
                stats['rounded_rounds']+=1
                if E>=4*(k*t)**2:
                    c1=comb(k,2)*(comb(k,2)-1)+1
                    q1=int(k*t/c1)
                    assert (q1-1)*c1*M*2<=E
                    stats['sharpened_rounds']+=1

def uncapped():
    G=2
    V=set(range(6))
    for k in [3,4,5]:
        E=aps(V,k)
        H=2**k*G
        best=max(H*len(Y)-len(aps(Y,k)) for Y in map(sites,range(1<<len(V))))
        # Integer z_i encodes z_i/2.
        for z in product(range(4),repeat=len(V)):
            q=sum(x*(2-x) for x in z)
            u=sum(prod(z[x] for x in e) for e in E)
            if 4*u>2**k*G*q: continue
            p=tuple(int(x>0) for x in z)
            S=H*sum(p)-sum(prod(p[x] for x in e) for e in E)
            assert H*sum(z)<=2*S<=2*best
            stats['feasible_vectors']+=1
            stats['uncapped_vectors']+=max(z)>2

if __name__=='__main__':
    compare()
    contact()
    exchange()
    projection()
    rounds()
    uncapped()
    print(json.dumps(dict(status="passed",**stats),sort_keys=True,indent=2))
