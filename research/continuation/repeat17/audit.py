# Check moves again from actual coordinates, with all disjoint choices,
# and the finite Cauchy estimates, independently of test.py.
from collections import Counter
from itertools import combinations
def energy(S):
    return sum(n*n for n in Counter(x-y for x in S for y in S).values())

def audit(n):
    runs=checks=0
    for mask in range(1<<n):
        B={x for x in range(n) if mask>>x&1}
        E=[(x,a) for a in range(1,n) for x in B if x+a in B and x+2*a in B]
        if not E:continue
        S={a for x,a in E}
        four={(x,a) for x,a in E if x+3*a in B}
        rem=[(x,a) for x,a in E if (x,a) not in four and (x-a,a) not in four]
        for a in S:
            A=[x for x,b in rem if a==b]
            assert len({x+i*a for x in A for i in range(3)})==3*len(A)
        D={v:{s*a for x,a in E if v in (x,x+a,x+2*a) for s in (-1,1)} for v in B}
        for v,V in D.items():
            for j in (1,-1,2,-2):
                cnt=sum(a+j*c in V for a in V for c in S)
                assert cnt**4<=len(V)**2*energy(V)*energy(S)
        for c in S:
            X=[x for x,a in E if a==c]
            for l in range(1,len(X)+1):
                for A in combinations(X,l):
                    T={x+i*c:x for x in A for i in range(3)}
                    if len(T)!=3*l:continue
                    runs+=1
                    for x,a in E:
                        Z=[x+i*a for i in range(3)]
                        def choices(z):
                            if z not in T:return (z,)
                            return (T[z],T[z]+c,T[z]+2*c)
                        moves=0
                        for left in choices(x):
                            for right in choices(x+2*a):
                                if (left+right)%2:continue
                                mid=(left+right)//2
                                if mid not in choices(x+a) or mid-left==a:continue
                                moves+=1
                                b=mid-left
                                assert b-a in (c,-c,2*c,-2*c)
                                assert any(u==v and (b==0 or b in D[u]) for u,v in zip(Z,(left,mid,right)))
                        if not moves:assert sum(z in T and z==T[z]+c for z in Z)<=2*sum(z not in T for z in Z)
                        checks+=1
    print('all disjoint families',runs,'triple comparisons',checks)
audit(12)
