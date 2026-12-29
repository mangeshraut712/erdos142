from orient import maxima,calc
from itertools import groupby
from pathlib import Path
d={int(t[0]):tuple(map(int,t[5:7])) for t in map(str.split,open('surplus.log'))}
tested=0
for s in open('orient.log'):
    t=list(map(int,s.split()))
    if len(t)==5:
        n,g,num,_,_=t
        M=maxima(n)
        assert len(M)==num
        R=[[(frozenset(x for x in A if x%2==i),frozenset(x for x in A if x%2!=i)) for A in M] for i in range(2)]
    else:
        i,j,b,l=t
        assert b==l
        if n in d and i==j==0:assert (b,l)==d[n]
        c,m,_=calc(g,R[i],R[j])
        assert c==m and b<=c
        if b<c:print(n,i,j,b,c,flush=True)
        tested+=1
print('tests',tested)
