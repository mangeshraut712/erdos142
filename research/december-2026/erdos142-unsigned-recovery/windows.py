from itertools import product,combinations
from random import Random
from collections import Counter
def second(b):
    return tuple(x-2*y+z for x,y,z in zip(b,b[1:],b[2:]))
for r in range(4,11):
    v=second(tuple(i%2 for i in range(r)))
    hits=[]
    for b in product((0,1),repeat=r):
        if len(set(b))==1:continue
        a=second(b)
        if a in (v,tuple(-x for x in v)) or tuple(2*x for x in a) in (v,tuple(-x for x in v)):hits.append(''.join(map(str,b)))
    if r==4:assert hits==['0011','0101','1010','1100']
    else:assert len(hits)==2
A=[0,6,7,13]
assert [x+5*j for x,j in zip(A,(0,0,1,1))]==[0,6,12,18]
assert [2*x+5*j for x,j in zip(A,(1,0,1,0))]==[5,12,19,26]
def words(A,k):
    for x,y in combinations(sorted(A),2):
        w=tuple(x+i*(y-x) for i in range(k))
        if all(z in A for z in w):yield w
def canon(w):return min(w,w[::-1])
def windows(A,q,r):
    R={a%q:a for a in A}
    for x,y in combinations(sorted(A),2):
        for a,b in [(x,y),(y,x)]:
            w=tuple((a+i*(b-a))%q for i in range(r))
            if all(z in R for z in w):
                u=tuple(R[z] for z in w)
                if u==canon(u):yield u
rng=Random(142)
c=Counter()
for k in range(5,9):
    q=17
    for _ in range(180):
        n=4*q
        A={i+q*rng.randrange(4) for i in range(q)}
        while W:=list(words(A,k)):A.remove(rng.choice(rng.choice(W)))
        B=set(windows(A,q,5))
        chains={}
        seen={}
        for scale in [1,2]:
            for h in range(q,2*n,q if scale==1 else 2*q):
                Y={scale*x+j*h:(x,j) for x in A for j in range(2)}
                assert len(Y)==2*len(A)
                for w in words(Y,k):
                    if scale==2 and w[-1]>=2*n:continue
                    c[scale]+=1
                    if scale==2:
                        step=w[1]-w[0]
                        chains.setdefault((h,step,w[0]%step),[]).append(w)
                    for i in range(k-4):
                        data=[Y[z] for z in w[i:i+5]]
                        v=canon(tuple(x for x,j in data))
                        assert v in B
                        if len({j for x,j in data})==1:continue
                        assert seen.setdefault(v,(scale,h,w[i:i+5]))==(scale,h,w[i:i+5])
        paid=[]
        for key,W in chains.items():
            while W:
                end=min(w[-1] for w in W)
                paid.append((key[0],end))
                W=[w for w in W if end not in w]
        ordinary=sum(v[0]==1 for v in seen.values())
        assert ordinary+(k-4)*len(paid)<=len(B)
        c['paid']+=len(paid)
        c['families']+=1
        c['windows']+=len(seen)
print(c)
