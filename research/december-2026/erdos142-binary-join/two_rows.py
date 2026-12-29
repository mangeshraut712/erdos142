from math import gcd
from row_switch import rows
def works(L,k,H):
    # In each stride row, every gap including the boundary has length < k.
    for d in range(1,(L-1)//(k-1)+1):
        for r in range(d):
            prev=r-d
            for x in sorted(x for x in H if x%d==r):
                if x-prev>k*d:return False
                prev=x
            if prev+k*d<L:return False
    return True
cases=0
for k in range(9,5000,2):
    for a in range(4, min(18,(k+1)//4)+1):
        p=2*a-1
        if k<=4*a or k%p or any(p%j==0 for j in range(2,p)): continue
        if any(gcd(k,d)>1 for d in range(2,a+1)):continue
        if any(gcd(k-2,d)>1 for d in range(2,2*a+1)):continue
        n=a*k-1
        H={j*(k-2)-1 for j in range(1,2*a+1)}
        assert works(n,k,{j*k-1 for j in range(1,a)})
        assert works(2*n,k,H)
        assert len({x%p for x in H})==p
        assert len({x%p for x in H if x%2==0})==a
        assert len({x%p for x in H if x%2==1})==a
        assert not any(works(2*n,k,{j*k-1-(j>i) for j in range(1,2*a)}) for i in range(2*a))
        cases+=1
        if cases<=3: print(k,a,n)
print('families',cases)
