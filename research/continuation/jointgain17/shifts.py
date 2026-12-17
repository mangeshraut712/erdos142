from check import *
from math import isqrt
from fractions import Fraction
assert __debug__
N=K=0
for n in range(3,17):
    ts=[sum(1<<x for x in T) for T in ap(set(range(n)))]
    r=[0]*(n+1)
    sets=[]
    for u in range(1,1<<n):
        b=u.bit_count()
        z=sum(u&t==t for t in ts)
        if z==0:
            r[u.bit_length()]=max(r[u.bit_length()],b)
        if b==3*z:
            U={x for x in range(n) if u>>x&1}
            L=ap(U)
            if len(set().union(*L))==b:sets.append((U,L))
    for i in range(1,n+1):r[i]=max(r[i],r[i-1])
    cap=min(q*r[n//q] for q in range(1,n+1) if n%q==0)
    for U,L in sets:
        s=len(L)
        l=isqrt(s*n-1)+1
        u=1+(n-l)//(2*l-1)
        assert r[u]*r[l]<=r[n]
        for D in product(*L):
            A=U-set(D)
            J=0
            for t in range(l):
                Y={x+t for x in A if x+t<n}-U
                j=max(i for i in range(s+1) for P in combinations(L,i) if defect(matrix(P,Y),i)==0)
                assert 3*j+2*len(Y)<=2*cap
                mixed=[set(T) for T in ap(U|Y) if Y.intersection(T)]
                V=U-set().union(*(T-Y for T in mixed if len(T&Y)==2))
                E={frozenset(T-Y) for T in mixed if len(T-Y)==2 and T-Y<=V}
                E.update(frozenset(pair) for T in L for pair in combinations(set(T)&V,2))
                assert sum(Fraction(1,1+sum(x in e for e in E)) for x in V)<=cap-len(Y)
                J+=j
                K+=1
            assert Fraction(3*J,2*l)<=cap-2*s+Fraction(cap,r[u])+Fraction(6*s*s,l)
            N+=1
print('deletions, shifts',N,K)
