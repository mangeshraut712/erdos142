from itertools import product, combinations
from collections import Counter
for R in (2,3,4):
    b=5
    H=4*b
    B=4*3**R*H
    Z=10*B
    q=20*Z*3**R+1
    A={}
    for j,a in product(range(R),range(3)):
        for i,u in product(range(R if a else 1),range(b)):
            r=Z*3**j+a*B+a*H*3**i+u
            assert r not in A
            A[r]=(r+q*(R*u*u+(2*j+1)*(a==2)),j,a)
    seen=set()
    rows=Counter()
    for x,z in combinations(A,2):
        y=(x+z)*pow(2,-1,q)%q
        if y not in A:continue
        X,j,a=A[x]
        Y,l,c=A[y]
        U,h,e=A[z]
        assert j==l==h
        t=(X+U-2*Y)//q
        assert t
        if t%2==0:continue
        assert t>0 and (t-1)//2%R==j and (a,c,e)==(0,1,2)
        for pair in combinations(sorted([x,y,z]),2):
            assert pair not in seen
            seen.add(pair)
        rows[(t-1)//2]+=1
    assert all(rows[t]>=R*(b-2*(t//R)) for t in range(2*R))
    print(R,len(A),[rows[t] for t in range(2*R)])
