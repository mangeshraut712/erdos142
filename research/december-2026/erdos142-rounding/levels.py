"""Enumerate independent choices of levels and check projected pair budgets."""
from itertools import product, combinations
from collections import Counter, defaultdict
from fractions import Fraction as F
from random import Random
rng=Random(142)
q=17
T=7*q
heights=(q,3*q,5*q)
def free(A,k):
    return not any(all(x+i*(y-x) in A for i in range(k)) for x,y in combinations(sorted(A),2))
def test(k,B):
    found=set()
    n=live=changed=0
    slots={}
    for bits in product(range(2),repeat=len(B)):
        A={v+b*T:v for v,b in zip(B,bits)}
        if not free(A,k):continue
        n+=1
        for h in heights:
            Y={2*v+j:v for v in A for j in (0,h)}
            for x,y in combinations(sorted(Y),2):
                if (y-x)%2==0:continue
                physical=[x+i*(y-x) for i in range(k)]
                if not all(p in Y for p in physical):continue
                W=tuple(A[Y[p]] for p in physical)
                assert len(set(W))==k
                live+=1
                changed+=int(len(set(bits))>1)
                assert (W[0]-2*W[1]+W[2])%T in (h,T-h)
                found.add((h,tuple(sorted(W))))
                for a,b in combinations(sorted(W),2):
                    word=W if W.index(a)<W.index(b) else W[::-1]
                    i,j=word.index(a),word.index(b)
                    assert slots.setdefault((a,b,i,j),(h,word))==(h,word)
    D=defaultdict(Counter)
    for h,W in found:
        for e in combinations(W,2):D[e][h]+=1
    peak=max((sum(F(1,i) for v in c.values() for i in range(1,v+1)) for c in D.values()),default=0)
    assert peak+k//2+(k%4!=0)<2*k
    return (n,live,changed,len(found),sum(len(c)>1 for c in D.values()))
for k in range(3,9):
    totals=[0]*5
    for h in heights:
        B=[(j-(j%2)*h)//2 for j in range(k)]
        while len(B)<9:
            x=rng.randrange(-2*T,2*T)
            if all((x-y)%q for y in B) and free(B+[x],k):B.append(x)
        totals=[a+b for a,b in zip(totals,test(k,B))]
    print(k,*totals)
