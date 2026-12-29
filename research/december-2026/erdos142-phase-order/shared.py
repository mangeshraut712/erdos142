from itertools import combinations
from math import comb
from collections import Counter
for D in (2,3):
 for m in range(3,7):
    groups=list(combinations(range(m),D))
    q=100*3**len(groups)+1
    H=[q*(2*i+1+(2*m if D==3 else 0)) for i in range(m)]
    M=10*m
    A={}
    for j,S in enumerate(groups):
        base=20*3**j+q*M
        x,z=base+2,base+4+q
        W=[x,z,2*x-z+H[S[0]],2*z-x+H[S[1]]]
        if D==3:W.append((x+z-H[S[2]])//2)
        for u in W:
            assert u%q not in A
            A[u%q]=u,j
    rows=Counter()
    for a,b in combinations(A,2):
        c=(a+b)*pow(2,-1,q)%q
        if c not in A:continue
        x,i=A[a]
        y,j=A[c]
        z,l=A[b]
        assert i==j==l
        h=abs(x+z-2*y)
        assert h
        if h in H:
            assert {2,4}<={s-20*3**j for s in (a,b,c)}
            rows[j,H.index(h)]+=1
    assert rows==Counter((j,i) for j,S in enumerate(groups) for i in S)
    for t in range(m+1):
        for T in combinations(range(m),t):
            assert len({j for j,i in rows if i in T})==comb(m,D)-comb(m-t,D)
    print(D,m,len(A),sum(rows.values()),2**m)
