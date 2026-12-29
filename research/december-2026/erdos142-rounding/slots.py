"""Compare modular intersections with the coprime-distance and extension test."""
from itertools import combinations
from math import gcd
for k in range(3,13):
    q=1009
    assert q>(k-1)**2
    pairs=list(combinations(range(k),2))
    costs=[]
    for i,j in pairs:
        d=j-i
        count=0
        for a,b in pairs:
            e=b-a
            # Normalize common endpoints to residues 0 and 1.
            first={(t-i)*pow(d,-1,q)%q for t in range(k)}
            second={(t-a)*pow(e,-1,q)%q for t in range(k)}
            possible=gcd(d,e)==1 and (i<d or a<e) and (j+d>=k or b+e>=k)
            assert possible==(first&second=={0,1})
            count+=possible
        costs.append(count)
    print(k,1+k*(k-1)+sum(costs),16*k,costs if k<=5 else '')

# FQ. Run with --joint to count joint charges after the EI checks.
import sys
from fractions import Fraction
from collections import defaultdict

def indices(bits):
    while bits:
        yield (bits&-bits).bit_length()-1
        bits &= bits-1

def joint(k,h,seed):
    types=[(i,j-i) for i,j in combinations(range(k),2)]
    if seed:
        import random
        random.Random(seed).shuffle(types)
    grids={(i,d):{Fraction(t-i,d) for t in range(k)} for i,d in types}
    pair=[]
    patterns=[]
    at=defaultdict(lambda:[0,0])
    for i,d in types:
        delta=(d+(-1)**i*(d%2)*h)//2
        for j,e in types:
            if len(grids[i,d]&grids[j,e])!=2:continue
            if e%2==0 and delta%(e&-e)!=(e&-e)//2:continue
            for p in range(1+(e%2==0)):
                bits=[(p+t//2)%2 for t in range(k)]
                for a,v in ((j,i),(j+e,i+d)):
                    y=(v+(v%2)*h)//2
                    for t in range(a%2,k,2):bits[t]=(y+(t-a)//2)%2
                mask=1<<len(pair)
                pair.append({i,i+d})
                row={i+Fraction(d*(t-j),e):bits[t] for t in range(k)}
                patterns.append(row)
                for x,b in row.items():at[x][b]|=mask

    adj=[]
    bad=[]
    for ends,row in zip(pair,patterns):
        once=twice=three=opposite=0
        for x,b in row.items():
            opposite|=at[x][1-b]
            meet=at[x][0]|at[x][1]
            three|=twice&meet
            twice|=once&meet
            once|=meet
        i,j=ends
        adj.append(opposite|three)
        bad.append(opposite)
    # Each component of parity-compatible options has a common point.
    remaining=(1<<len(pair))-1
    count=0
    while remaining:
        pool=remaining
        group=[]
        parts=[]
        while pool:
            def key(a):
                return (0 if pool==remaining else -(adj[a]&pool).bit_count(),
                        (adj[a]&remaining).bit_count())
            u=min(indices(pool),key=key)
            common=set(patterns[u])
            comp=1<<u
            keep=[]
            for mask,sites in parts:
                if mask & ~bad[u]:
                    common &= sites
                    comp |= mask
                else:keep.append((mask,sites))
            pool ^= 1<<u
            if not common:continue
            parts=keep+[(comp,common)]
            for v in group:
                a,b=patterns[u],patterns[v]
                shared=a.keys() & b.keys()
                assert len(shared)>=3 or any(a[x]!=b[x] for x in shared)
            group.append(u)
            remaining ^= 1<<u
            pool &= adj[u]
        for mask,sites in parts:
            assert sites and all(sites<=patterns[v].keys() for v in indices(mask))
            for v in indices(mask):
                for w in set(group)-set(indices(mask)):
                    a,b=patterns[v],patterns[w]
                    assert any(a[x]!=b[x] for x in a.keys() & b.keys())
        count+=1
    return count

if "--joint" in sys.argv:
    for k in range(10,16):
        seeds={14:[0,0,2,0,0,0,4,4],15:[2,0,3,0]}
        charges=[joint(k,2*i+1,z) for i,z in enumerate(seeds.get(k,[0]*8))]
        print(k,charges,max(charges)+k,16*k,flush=True)
        assert max(charges)<15*k

# Physical cover costs. At k >= 17 the distance 16 needs H modulo 32.
if "--physical" in sys.argv:
    for k in range(16,21):
        modulus=1 << ((k-1).bit_length())
        # The parity and two-part tests need H mod 2*largest two-part,
        # which is modulus for k in this range.
        for h in range(1,modulus,2):
            c=joint(k,h,0)
            print("physical",k,h,c,30*k,flush=True)
            assert c < 30*k
