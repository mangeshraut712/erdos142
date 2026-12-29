from collections import Counter
from random import Random
from itertools import combinations
rng=Random(142)
def words(A,k):
    for x,y in combinations(sorted(A),2):
        d=y-x
        if all(x+i*d in A for i in range(2,k)):yield x,d
c=Counter()
for k in range(5,11):
    for rep in range(140):
        A=set(range(36))
        while True:
            W=list(words(A,k))
            if not W:break
            x,d=rng.choice(W); A.remove(x+rng.randrange(k)*d)
        P={x for x in A if rng.randrange(16)==0}
        B=A-P
        M=6
        pay={q:set() for q in range(1,2*M,2)}
        for x,d in words(B,(k+1)//2):
            if d%4!=2:continue
            for q,S in pay.items():
                for sign in [-1,1]:
                    if all(x+d//2+sign*q+i*d in B for i in range(k//2)):
                        S.add(2*x+q*(x%2+2*(sign==1)))
        if k>=7:
            for x,d in words(B,4):
                if d%2==0:continue
                if x%2:x+=3*d;d=-d
                for q,S in pay.items():
                    if all(x+i*d+2*q in B for i in (4,5)) or all(x-i*d-2*q in B for i in (1,2)):
                        S.add(2*x)
        else:
            for x,d in words(B,3):
                if d%2==0:continue
                for y,a in [(x,d),(x+2*d,-d)]:
                    for q,S in pay.items():
                        if (y-a-2*q if y%2==0 else y+3*a+2*q) in B:
                            S.add(2*y+q*(y%2))
        for q,S in pay.items():
            T={2*x+q*(x%2+2*i) for x in B for i in (0,1)}
            assert S<=T and not any(words(T-S,k))
            for _,d in words(T,k):c[k,d%2]+=1
            c['tests']+=1
print(c)

# DH. Enumerate modular triples and all pairs of overlapping rows.
from itertools import permutations
def check_dh(q):
    links={}
    for a,b in combinations(range(q),2):
        links[a,b]={2*a-b,2*b-a,(a+b)*pow(2,-1,q)}
        links[a,b]={x%q for x in links[a,b]}
    total=0
    for (a,b),L in links.items():
        assert len(L)==3
        for x,y in combinations(sorted(L),2):
            assert not links[x,y]&{a,b}
            total+=1
    return total
print('DH overlaps',sum(check_dh(q) for q in range(11,102,2) if all(q%i for i in (3,5,7))))

from fractions import Fraction
from math import comb
checks=0
for q in (11,13):
    for A in combinations(range(8),7):
        rows=[set(t) for t in combinations(A,3) if any((sum(t)-3*x)%q==0 for x in t)]
        for R,S in combinations(rows,2):
            if len(R&S)!=2:continue
            U=R|S
            x,=R-S
            y,=S-R
            blocks=[T-{z} for z,W in [(x,R),(y,S)] for T in rows if z in T and T!=W]
            b=sum(bool(T&U) for T in blocks)
            c=len(blocks)-b
            bound=sum(Fraction(2*(-1)**i*comb(c,i),3*(4+2*i)*comb(4+2*i+b,b)) for i in range(c+1))
            wins=0
            for p in permutations(A):
                if max(p.index(x),p.index(y))>=min(map(p.index,R&S)):continue
                if all(min(map(p.index,T))<p.index(z) for z,W in [(x,R),(y,S)] for T in rows if z in T and T!=W):wins+=1
            assert Fraction(wins,5040)>=bound
            checks+=1
print('DH integral',checks)
