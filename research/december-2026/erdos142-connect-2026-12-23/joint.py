from fractions import Fraction
from math import log
from collections import Counter,defaultdict
from itertools import product
from random import Random
from shifts import families
from linear import aps
from catalog import bits

def crt():
    tests=shifts=0
    for n,B,v,e in families():
        A=set(bits(B))
        E=aps(A,3);assert len(E)==e
        for mod in (2,3,5,6,7):
            for i in range(mod):
                row={x//mod for x in A if x%mod==i}
                if not row:continue
                G=len(aps(row,3));assert 3*G<=len(row)*v
                labels=(0,1,3) if mod==7 else ((0,1) if mod>2 else (0,))
                copied={mod*x+c for x in row if x<n//mod for c in labels}
                score=len(copied)-len(aps(copied,3))/v
                assert len(labels)*(len(row)-G/v-1)<=score<=len(A)-e/v
                shifts+=1
        for mods in ((2,3),(3,5),(2,3,5),(5,7)):
            Q=1
            for q in mods:Q*=q
            if n<Q:continue
            for j in range(3):
                data=[(x+j*d,(x*3//n,d%2)) for x,d in E]
                dist=Counter(z for x,z in data)
                H=sum(c/e*log(e/c) for c in dist.values())
                maxatom=max(Counter(x%Q for x,z in data).values())/e
                lower=0
                for q in mods:
                    J=Counter((x%q,z) for x,z in data)
                    tv=sum(abs(q*J[i,z]-dist[z]) for i in range(q) for z in dist)/(2*q*e)
                    lower+=2*tv*tv
                assert lower<=log(Q*maxatom)+H+1e-10
                tests+=1
    print('replication',shifts,'labelled CRT samples',tests)

def enlarge():
    rng=Random(102)
    trials=extra=0
    for p in [3,5,7,11]:
        for j in range(170):
            a=rng.choice([1,2]);P=a*p*p
            n=P+rng.randrange(4,115)
            U={x for x in range(n-P) if rng.randrange(5)<2}
            E=len(aps(U,3))
            W=sum(2*y-x+w in U and (x-y)%p!=0 and x<2*y-x+w for x,y in product(U,repeat=2) for w in (P,-P))
            i=rng.randrange(p);l=rng.randrange(1,p)
            row={x for x in U if x%p==i}
            A={x for x in row|{x+P for x in row} if rng.randrange(5)}
            Y=A|{x+a*p*((l*(x-i))%p) for x in U-row}
            assert len(Y)==len(U)-len(row)+len(A) and all(0<=x<n for x in Y)
            assert len(aps(Y,3))<=len(aps(A,3))+3*E+2*W
            trials+=1;extra+=len(A)>len(row)
    print('distinct-row enlargement tests',trials,'larger',extra)
    cases=0
    for p in [3,5,7,11]:
        for s in product(range(3),repeat=p):
            D={i for i,x in enumerate(s) if x==2}
            if all(not s[(2*i-j)%p] for i,j in product(D,D) if i!=j):
                assert sum(s)<=p+1
                cases+=1
    print('representative support patterns',cases)
if __name__=='__main__':crt();enlarge()
