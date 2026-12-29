from itertools import product,combinations
from random import Random
from math import gcd
Q=10**18+3
U=90
rng=Random(142)
c=[rng.randrange(Q//30) for _ in range(5)]
def site(i,x,y,u):
    return sum(a*b for a,b in zip(c,(i,x,*y)))+Q*(x*x+(i==2))+sum(z*z for z in y)+U*u
A={site(i,x,y,u) for i,x,y,u in product(range(3),range(3),product(range(3),repeat=3),range(2))}
assert len(A)==486
assert all(a==b or 2*b-a not in A for a in A for b in A)
pairs=set()
for j in (0,1):
    q=Q+2*j
    for b in range(1,101):assert len({b*a%q for a in A})==len(A)
    for t in (0,1):
        p=[int(z<j*(2*t+1)) for z in range(3)]
        used=set()
        for u in range(2):
            a,b,d=[site(i,1+(i-1)*t,[1+(i-1)*z for z in p],u) for i in range(3)]
            assert a+d==2*b+q*(2*t+1)
            assert used.isdisjoint((a,b,d))
            used.update((a,b,d))
            for pair in combinations((a,b,d),2):
                assert pair not in pairs
                pairs.add(pair)
print(len(A),'sites, gcd',gcd(Q,Q+2),'4 heights,',len(pairs),'distinct pairs, separation through 100')
