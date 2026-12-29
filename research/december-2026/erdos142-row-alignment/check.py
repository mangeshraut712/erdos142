from itertools import product
from collections import Counter
from random import Random
rng=Random(142)
def starts(A,j):
    return {(x,y-x) for x in A for y in A if x<y and
            all(x+i*(y-x) in A for i in range(2,j))}
M=3
Q=range(1,2*M,2)
counts=Counter()
for k in range(6,11):
    a,b=(k+1)//2,k//2
    for trial in range(35):
        B=set(range(32))
        while W:=starts(B,k):
            x,d=rng.choice(sorted(W))
            B.remove(x+d*rng.randrange(k))
        rows={}
        for r,q in product(range(2),Q):
            C={x//2 for x in B if x%2==r}
            A={2*x+i*q for x in C for i in range(2)}
            for j in {a,b,k}:
                actual={(x,d) for x,d in starts(A,j) if d%2}
                decoded={(2*x+i*q,d) for x,d in starts(C,(j+1)//2) if d%2
                         for i in range(2) if all(x+(d+(2*i-1)*q)//2+t*d in C for t in range(j//2))}
                assert decoded==actual
            pay={x for x,d in starts(A,k)}
            assert all(d%2 for x,d in starts(A,k))
            counts['ordinary']+=len(pay)
            rows[r,q]=A-pay
        for t,u,h in product(Q,repeat=3):
            R,S=rows[0,t],rows[1,u]
            Y={2*x for x in R}|{2*x+h for x in S}
            paid=set()
            for r,U,V in [(0,R,S),(1,S,R)]:
                for x,d in starts(U,a):
                    if d%2 and all(x+(d+(2*r-1)*h)//2+i*d in V for i in range(b)):
                        paid.add(2*x+r*h)
                        counts['words']+=1
            assert paid=={x for x,d in starts(Y,k)}
            assert not starts(Y-paid,k)
            counts['paid']+=len(paid)
            counts['tests']+=1
print(counts)
