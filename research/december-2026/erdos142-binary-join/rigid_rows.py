from math import gcd
from functools import reduce
cases=0
def free(N,k,holes):
    for d in range(1,(N-1)//(k-1)+1):
        for r in range(d):
            last=r-d
            for x in sorted(h for h in holes if h%d==r):
                assert x-last<=k*d
                last=x
            assert last+k*d>=N
for k in range(5,102,2):
    for a in range(2,(k-1)//2+1):
        if any(gcd(k,d)>1 for d in range(1,2*a+1)): continue
        n=a*k-1
        row={j*k-1 for j in range(1,a)}
        base={2*x+b for x in row for b in (0,1)}
        opt={j*k-2 for j in range(1,2*a)}
        free(n,k,row)
        free(2*n,k,opt)
        assert len(opt-base)==a
        assert len(base-opt)==a-1
        assert {x//2 for x in opt if x%2==0}==row
        for j in range(a):
            assert not base.intersection(range(2*j*k,2*j*k+k))
        cases+=1
print(cases,'rigid row families passed')
