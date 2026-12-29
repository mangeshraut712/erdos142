from itertools import combinations
from math import gcd
tested=reverse=arcs=0
for h in range(3,16,2):
 A=[]
 for x in range(2*h):
    if x%h in A or any(2*y-x in A for y in A):continue
    A.append(x)
 for v in range(h):
    if gcd(v,h)!=1:continue
    counts={}
    for c in range(2*h):
        f={x:x+(c-((2*(2*v+1)*x+c)%(2*h)))//2 for x in A}
        assert len(set(f.values()))==len(A)
        for X in combinations(A,3):
            a,b,d=sorted(X,key=f.get)
            if f[a]+f[d]==2*f[b]:
                assert abs(a+d-2*b)==h
                counts[X]=counts.get(X,0)+1
                reverse+=1
    for X in combinations(A,3):
        for y in X:
            a,z=sorted(set(X)-{y})
            if abs(a+z-2*y)!=h:continue
            r=((2*v+1)*(z-a))%(2*h)
            assert counts.get(X,0)==h-min(r,2*h-r)
            tested+=1
# arbitrary source, allowing repeated residues
for h in range(1,10,2):
 E=[]
 for x in range(26):
    if x-h in E or any(abs(a+x-2*b) in (0,h) or abs(a+b-2*x)==h for a in E for b in E):continue
    E.append(x)
 for u in range(h):
    if gcd(u,h)!=1:continue
    for l in range(1,8):
        for c in range(8*h):
            f=[]
            for x in E:
                r=((8*u+l)*x+c)%(8*h)
                if r<l*h:f.append((l*x+c-r)//8)
            assert len(set(f))==len(f)
            assert all(2*b-a not in f for a,b in combinations(sorted(f),2))
            if f:assert max(f)-min(f)<l*(25+h)/8
            arcs+=1
print(tested,'word averages,',reverse,'image occurrences,',arcs,'arc maps')
