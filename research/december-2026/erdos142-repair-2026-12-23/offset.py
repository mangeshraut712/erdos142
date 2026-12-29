"""Exhaustive complete non-doubling progressions in the full triple cost.
Recount every positive certificate from endpoints, ignoring the masks' old-pair flag."""
from critical import bounds
from cases import allsets
from itertools import combinations
from collections import defaultdict,Counter
from fractions import Fraction as Q
from catalog import bits
import sys
lo,hi=bounds(2)
rows=iter(open('full3'))
checks=Counter()
maxima={}
def record(name,rank,data):
    if name not in maxima or maxima[name][0]<rank:maxima[name]=(rank,data)
for n,m,e,B,iv in allsets(3):
    E=[]
    G=defaultdict(list)
    L=list(bits(B))
    for i,j in combinations(L,2):
        for y in L:
            if i==y or y==j:continue
            t=abs(i+j-2*y)
            if t<n:
                mask=(1<<i)|(1<<j)|(1<<y)
                if t:G[t].append(mask)
                else:E.append(mask)
    assert len(E)==e
    def bill(t,Z):
        return len([x for x in G[t] if not x&Z])+2*(sum(not x&Z for x in E)-e)
    good={}
    for t in range(1,n):
        prev=0
        for v in sorted(set(iv)):
            k,N,T,M,g,fee,s,r,y,Z,calls=map(int,next(rows).split())
            assert (k,N,T,M,g)==(3,n,t,B,e) and Q(fee,s)==v
            assert 2*r==s*len(G[t])
            cut=int(e*lo*s)+1
            assert int(e*hi*s)==cut-1
            assert prev*s<=y<=cut and not Z&~B
            prev=min(e*lo,Q(y,s))
            if y<cut:
                assert 2*y==2*fee*Z.bit_count()+s*bill(t,Z)
                checks['verified']+=1
            else:checks['at cap']+=1
            if v==iv[1]:
                checks['heights']+=1
                kind='initial' if r<cut else 'constructed' if y<cut else 'blocked'
                checks[kind]+=1
                if kind=='constructed':
                    good[t]=Z,Q(r,s),Q(y,s)
    for c in good:
        for step in range(1,n-c):
            if c-step in good or c+step not in good:continue
            grid=[];q=c
            while q in good:
                grid.append(q)
                q+=step
            if any(2*t in grid for t in grid):continue
            r=(len(grid),Q(e,m),n)
            spec=(n,m,B,e,iv[1],c,step,grid)
            checks['progressions']+=1
            record('offset',r,spec)
            if q<n:continue
            if c<=step:
                record('whole',r,spec)
                if step==2:record('odd',r,spec)
            if len(grid)<3:continue
            for Z in set(good[q][0] for q in grid):
                U=2*iv[1]*Z.bit_count()
                vals=[(U+bill(q,Z))/2 for q in grid]
                if max(vals)<e*lo:
                    record('common',(len(grid),-Q(Z.bit_count(),m),n),spec+(list(bits(Z)),max(vals)))
                    if c<=step:record('commonWhole',r,spec+(list(bits(Z)),max(vals)))
assert next(rows,None)==None
print(checks)
for name,(rank,spec) in maxima.items():print(name,rank,spec)

