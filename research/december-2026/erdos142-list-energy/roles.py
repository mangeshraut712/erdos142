from itertools import combinations
from fractions import Fraction as F
for k in range(5,13):
    count=[0,0]
    for i,j in combinations(range(k),2):
        b=lambda r:(r-i)%2
        a=lambda r:F(r-i,j-i)
        c=lambda r:a(r)*b(j)-b(r)
        if b(j):
            t,u=next((t,u) for t,u in combinations([v for v in range(k) if v not in (i,j)],2) if b(t)==b(u))
            v=i if not b(t) else j
            assert c(t)*c(u)!=0
            assert ((u-v)*a(t)+(v-t)*a(u))/(u-t)==a(v)
            assert (u-v)*c(t)+(v-t)*c(u)==0
        else:
            t,u=[v for v in range(k) if b(v)][:2]
            assert c(t)==c(u)==-1 and a(t)!=a(u)
        count[b(j)]+=1
    print(k,*count)
