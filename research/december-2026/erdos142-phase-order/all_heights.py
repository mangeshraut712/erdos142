from itertools import product,combinations
from collections import Counter
for b in [(5,), (4,5), (4,4,5)]:
    D=1
    place=[]
    for n in b:
        place.append(D)
        D*=2*n
    R=4
    H=4*D
    B=4*3**R*H
    q=20*B+1
    A={}
    for j in range(3):
        for i in range(R if j else 1):
            for u in product(*(range(n) for n in b)):
                p=sum(2**l*x*x for l,x in enumerate(u))
                r=j*B+j*H*3**i+sum(x*y for x,y in zip(place,u))
                assert r<q and r not in A
                A[r]=(r+q*(p+(j==2)),j,i,u)
    used=set()
    counts=Counter()
    for x,z in combinations(A,2):
        y=(x+z)*pow(2,-1,q)%q
        if y not in A:continue
        h=A[x][0]+A[z][0]-2*A[y][0]
        assert h and h%q==0
        if h%2==0:continue
        assert sorted((A[x][1],A[z][1]))==[0,2] and A[y][1]==1
        assert h>0
        for pair in combinations(sorted((x,y,z)),2):
            assert pair not in used
            used.add(pair)
        counts[h//q]+=1
    for t in range(2**len(b)):
        assert counts[2*t+1]>=R*__import__('math').prod(n-2*((t>>j)&1) for j,n in enumerate(b))
    print(b,len(A),[counts[2*t+1] for t in range(2**len(b))])
