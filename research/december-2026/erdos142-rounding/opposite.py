"""Paired residue orders, exact cut sizes and center imbalance."""
from itertools import combinations
from math import gcd
from cmath import exp,pi
def check(A,h):
    rows=[(x,y,z,(x+z-2*y)//h) for x,z in combinations(A,2) for y in A if abs(x+z-2*y)==h]
    tested=0
    best=[0,0,0]
    for t in range(1,h):
        if gcd(2+2*t,h)!=1 or gcd(2-2*t,h)!=1:continue
        total=0
        signed=[]
        for c in range(h):
            r={x:(2*t*x+c)%h for x in A}
            C=sum(((2*t*x+c)//h-(2*t*z+c)//h)%2 for x,y,z,s in rows)
            I=sum(s*(r[x]+r[z]-2*r[y]) for x,y,z,s in rows)//h
            total+=C
            signed.append(I)
            for sign in (1,-1):
                X={2*x+(r[x] if sign==1 else h-1-r[x])+i*h:x for x in A for i in range(2)}
                actual=set()
                for l,m,b in combinations(sorted(X),3):
                    if l+b==2*m:
                        x,y,z=X[l],X[m],X[b]
                        actual.add((min(x,z),y,max(x,z),(x+z-2*y)//h))
                expected={(x,y,z,s) for x,y,z,s in rows if sign*(r[x]+r[z]-2*r[y])!=s*h}
                assert actual==expected and 2*(len(rows)-len(actual))==C+sign*I
            tested+=1
            if C+abs(I)>sum(best[:2]):best=[C,abs(I),(t,c)]
        assert total==2*sum(min(t*(z-x)%h,t*(x-z)%h) for x,y,z,s in rows)
        for j in range(1,h):
            w=exp(-2j*pi*j/h)
            direct=sum(I*w**c for c,I in enumerate(signed))/h
            source=sum(s*(w**(-2*t*x)+w**(-2*t*z)-2*w**(-2*t*y)) for x,y,z,s in rows)
            assert abs(direct+source/(h*(1-w)))<1e-8
    return tested,rows,best
count=cases=0
witness=None
for n in range(5,19):
    for g in range(n,0,-1):
        opt=[A for A in combinations(range(n),g) if not any(x+z==2*y for x,y,z in combinations(A,3))]
        if opt:break
    for A in opt:
        for h in range(5,n,2):
            B=[x for x in A if x+h<=n]
            if len(B)<3 or len({x%h for x in B})<len(B):continue
            tests,rows,best=check(B,h)
            count+=tests
            cases+=1
            if len(rows)>=4 and best[1]>=3 and witness is None:witness=(n,A,h,B,rows,best)
print(cases,count)
print(witness)
