"""Exact finite tests of level divisibility, parity, and slope concentration."""
from itertools import product,combinations
from random import Random
rng=Random(142)
T=41
P=[a+3*b+9*c for a,b,c in product(range(2),repeat=3)]
R=len(P)
den=101
def aps(A,k):
    return {tuple(A[x+i*(y-x)] for i in range(k)) for x,y in combinations(sorted(A),2)
            if all(x+i*(y-x) in A for i in range(k))}
for k in range(3,7):
    count=hits=eligible=0
    for p in range(2,R//2+1):
        for test in range(8):
            d=rng.choice((2,4,6))
            b=[1+i*d for i in range(k)]
            b+=rng.sample([x for x in range(T) if x not in b],10-k)
            while True:
                a=[p*rng.randrange(20) if j<k else rng.randrange(120) for j in range(10)]
                if not aps({x+T*u:i for i,(x,u) in enumerate(zip(b,a))},k):break
            base=aps(dict(zip(b,range(10))),k)
            for row in base:
                if len({b[i]%2 for i in row})==1 and all((a[i]-2*a[j]+a[l])%p==0 for i,j,l in zip(row,row[1:],row[2:])):
                    eligible+=1
            for j in range(den):
                col=[R*((a[i]*den+j*b[i]*p)%(p*den))//(p*den) for i in range(10)]
                Y={x+3*T*(3*P[col[i]]+(x-P[col[i]])%2):i for i,x in enumerate(b)}
                assert all(x%2==0 for x in Y)
                actual=aps(Y,k)
                expected={row for row in base if len({(b[i]%2,col[i]) for i in row})==1}
                assert actual==expected
                for row in actual:
                    assert all((a[u]-2*a[v]+a[w])%p==0 for u,v,w in zip(row,row[1:],row[2:]))
                hits+=len(actual)
                count+=1
    assert hits*R<=eligible*(2*den+2*R)
    print(k,count,eligible,hits)
# Exact grid check: both slope and intercept, denominator R*101.
# For step coprime to the denominator the two coordinates are uniform.
for k in range(3,7):
    D=101*R
    hits=sum(len({(u+i*v)%D//101 for i in range(k)})==1 for u in range(D) for v in range(D))
    expected=R*sum(101-(k-1)*abs(v) for v in range(-100//(k-1),101) if (k-1)*abs(v)<=100)
    assert hits==expected
    print("grid",k,hits,D*D)
