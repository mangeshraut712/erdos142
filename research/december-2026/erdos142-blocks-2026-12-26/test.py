from math import ceil, floor, log2, sqrt, isqrt, log
from functools import lru_cache
from collections import Counter
C=Counter()
def g(x):
    i=isqrt(int(x))
    return 0 if i<4 else (i-4+min(1,(x-i*i)/((i*i-1).bit_length())))/32
@lru_cache(None)
def R(n):
    return ceil(n*2**-g(log2(1+n)))
for n in range(1,100001):
    assert 0<=R(n)-R(n-1)<=1
    C['increments']+=1
for n in range(1,501):
 for m in range(1,n+1):
    assert R(n+m)<=R(n)+R(m)
    assert R(2*n*m)>=R(n)*R(m)
    C['products and splits']+=1
for n in [2**16,2**17,2**18,2**19,2**20,2**21]:
    # At small lengths choose a smaller stride cutoff to exercise both branches.
    L=n//4
    for P in (8,128,1024,n.bit_length()**4):
        if P>n//4: continue
        m=floor(n*2**-g(log2(1+ceil(n/P))))
        L=min(n//4,m)
        c=(2*P*m+L-1)//L
        for q in range(1,n+1):
            a,b=divmod(n,q)
            cap=(q-b)*R(a)+b*R(a+1)
            assert m<=cap+c*(L//q)
            C['row tests']+=1
            if m>cap: C['positive shortfalls']+=1
def ld(x):
    # log2 of 1+2^x at large x
    return x+log2(1+2.**(-x))
for i in range(12,151):
    w=(i*i-1).bit_length()
    for j in range(i*i+(w+1)//2,i*i+3*w//4+1):
        p=4*log2(j+1)
        # At powers of two b=j+1. Diagnostics omit exponentially small rounding.
        T=log2(21/13)+3+2*p+log2(j*log(2))
        assert g(ld(j))-g(ld(j-p))>1/128
        for u in range(64,int(T*64)+1):
            x=u/64
            assert g(ld(j))-g(ld(j-x))>x/(256*T)
            C['selection probes']+=1
        C['ramp lengths']+=1
# Integer test at much larger scales, including the L=m branch.
for b in (32,128,512,2048,8192):
    n=1<<b
    P=(b+1)**4
    m=n>>isqrt(b)//32
    L=min(m,n//4)
    c=(2*P*m+L-1)//L
    for q in (1,P//2,P-1,P):
        assert c*(L//q)>=m
        C['large charges']+=1
    assert c*L<2*P*m+L
print(C)
