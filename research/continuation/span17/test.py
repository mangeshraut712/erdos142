from collections import Counter
from itertools import combinations
from functools import lru_cache
from fractions import Fraction as Q
import json
assert __debug__
stats=Counter()
@lru_cache(None)
def aps(n,k):
    return [(sum(1<<(x+i*d) for i in range(k)),d) for d in range(1,(n-1)//(k-1)+1) for x in range(n-(k-1)*d)]
def solve(n,k,allowed):
    # All unions of disjoint APs with no extra induced AP, in ascending edge order.
    edges=aps(n,k)
    best=0
    def visit(start,b,j):
        nonlocal best
        best=max(best,j)
        stats['unions']+=1
        for i in range(start,len(edges)):
            e,d=edges[i]
            if b&e or not allowed(d):continue
            a=b|e
            if any(f&a==f and f&e and f!=e for f,_ in edges):continue
            visit(i+1,a,j+1)
    visit(0,0,0)
    return best
rows=json.load(open('../certificates/interval_profile.json'))['runs']
r={(row['N'],row['k']):row['r'] for row in rows}
for k in (3,4,5):
    eq=[]
    best=[]
    for row in rows:
        if row['k']!=k:continue
        n=row['N'];R=r[n,k]
        top=max(2*j-e for j,e in enumerate(row['edges']))
        assert (k-1)*top<=(2*k-1)*R
        s=solve(n,k,lambda d:True)
        assert (k-1)*s<=R
        assert ((k-1)*s==R)==((k-1)*top==(2*k-1)*R)
        if (k-1)*s==R:eq.append(n)
        short=solve(n,k,lambda d:d%2==0 and 2*(k-1)*d<=n)
        best.append((Q((k-1)*short,R),n))
        stats['profiles']+=1
    print(k,'equal lengths',eq,'best even half-span through 26',max(best))
    for n in range(k,14):
        edges=aps(n,k)
        assert max(b.bit_count() for b in range(1<<n) if not any(b&f==f for f,d in edges))==r[n,k]
        for b in range(1<<n):
            E=[(f,d) for f,d in edges if b&f==f]
            if any(a&c for (a,_),(c,_) in combinations(E,2)):continue
            m=b.bit_count();h=len(E)
            for u in range(1,n):
                for z in [2,3,4]:
                    if z>n:continue
                    rank=sum(r[len(range(i,n,z)),k] for i in range(z))
                    loss=sum(d%z!=0 for f,d in E)
                    assert m-h+loss<=rank
                I=(1<<u)-1
                outside=r[u,k]+r[n-u,k]
                cut=sum(bool(f&I and f&~I) for f,d in E)
                assert m-h+cut<=outside
                for mask,size in [(I,u),(~I,n-u)]:
                    l=(mask&b).bit_count()
                    assert cut<=(k*r[size,k]-(k-1)*l)
                paid=cut+r[n,k]-outside
                assert (2*k-1)*paid+m-k*h<=(2*k-1)*r[n,k]-(k-1)*(2*m-h)
                stats['cuts']+=1
print(stats)
from math import lcm
for row in rows:
    k=row['k'];N=row['N'];R=row['r']
    top=max(2*j-e for j,e in enumerate(row['edges']))
    b=next(j for j,e in enumerate(row['edges']) if 2*j-e==top)
    h=row['edges'][b];i=b-k*h;loss=R-b+h
    assert i>=0 and loss>=0
    for D in range(3,N//k+1):
        if N%D:continue
        n=N//D; E=D*r[n,k]-R
        for M in range(1,5):
            for J in range(2,n+1):
                F=sum(sum(r[len(range(j,N,a)),k] for j in range(a))-R for a in range(2,M+1))
                cuts=[n+j*n//J for j in range(1,J)]
                F+=sum(r[u,k]+r[N-u,k]-R for u in cuts)
                P=J+M-2
                length=(n+J-1)//J
                step=lcm(*range(1,M+1))
                s=solve(n,k,lambda d:d%step==0 and (k-1)*d<=length)
                assert r[n,k]-(k-1)*s<=(k+1)*E+(k-1)*F+(k+1+(k-1)*P)*loss+i
                stats['eq4']+=1
print('additional direct gap checks',stats['eq4'])
