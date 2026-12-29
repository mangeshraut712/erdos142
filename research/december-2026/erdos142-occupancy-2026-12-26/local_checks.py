"""Arithmetic checks independent of the table searches."""
from itertools import combinations,product
from collections import Counter
def cost(n):
    edges=[sum(1<<(i+t*d) for t in range(3)) for d in range(1,n) for i in range(n-2*d)]
    e=[n*n]*(n+1)
    for mask in range(1<<n):
        m=mask.bit_count()
        e[m]=min(e[m],sum(mask&f==f for f in edges))
    r=e.count(0)-1
    return r,[y-x for x,y in zip(e[r:],e[r+1:])]
def path(a,b):
    j=max(0,(2*a+1-b)//4)
    return j*(2*a+1-b)-2*j*(j+1)
def as_test(limit):
    row=[cost(n) for n in range(9)]
    assert row[2:8]==[(2,[]),(2,[1]),(3,[2]),(4,[4]),(4,[2,4]),(4,[1,3,5])]
    print("triple cost rows 1..8",row[1:])
    count=0
    for q in range(2,limit+1):
        for N in range(2*q+1,7*q+1):
            a,r=divmod(N,q)
            x,U=row[a];y,V=row[a+1]
            rank=(q-r)*x+r*y
            h=0
            for d,price in enumerate(sorted(U*(q-r)+V*r),1):
                h+=price
                m=rank+d;b=N-m
                c=m//2
                if N<=6*q:assert c*(m-c-1-b)>=q*h
                elif q==2:assert path(c,b)+path(m-c,b)>=q*h
                else:assert (2*m-N-1)**2-4>=4*q*h
                count+=1
    print("AS.2 positive costs compared",count,"q through",limit)
def near():
    total=0
    for L in range(3,10):
        Q=2*L-1
        for size in range(1,5):
            for gaps in product(range(Q,2*Q+3),repeat=size-1):
                A=[1]
                for g in gaps:A.append(A[-1]+g)
                if any(abs(a+c-2*b)<Q for a,b,c in product(A,repeat=3) if a!=b or b!=c):continue
                B={a+i for a in A for i in range(L)}
                for a in A:
                    E=Counter(a+c-2*b for b,c in product(A,repeat=2))
                    M=Counter(b+c-2*a for b,c in combinations(A,2))
                    for sign,u in [(-1,a-1),(1,a+L)]:
                        assert u not in B
                        v=L//2+E[-sign*Q]+2*M[sign*Q]+M[sign*(Q+1)]
                        actual=sum(2*y-u in B for y in B)+sum(2*u-y in B for y in B)//2
                        assert v==actual,(A,L,u,v,actual)
                        total+=1
    print("AU.1 direct insertion comparisons",total)
def reflection():
    count=0
    for P in range(1,1001):
        for z in range(P//3+1):
            for D in (3,4,5,37,1111):
                assert (P-z)*(1+D)-2*(P-2*z)*(D-2)==2*P-(D-3)*(P-3*z)<=2*P
                count+=1
    print("AU.2 reflection arithmetic",count)
if __name__=="__main__":
    as_test(128)
    near()
    reflection()
