from fractions import Fraction as F
from itertools import product

def area(bits):
    m=len(bits)
    q=period
    vals=[(i*sum(bits[:q])-q*sum(bits[:i])) for i in range(m+1)]
    u,v=vals.index(min(vals)),vals.index(max(vals))
    assert max(vals)-min(vals)==q-1
    return sum(F(1,q*q*(m-a-(m-b)%q)) for a,b in [(u,v),(v,u)])

for period in (2,3):
    checks=0
    for k in range(9,81):
        for r in range(k,period*(k-1)+1):
            count=lambda l:max(0,r-l+1)
            assert sum(count(j*k)-count(j*k+1) for j in range(1,period))==r//k
        for p in product(range(2),repeat=period):
            if len(set(p))==1: continue
            for j in range(1,period):
                L=j*k
                bits=(p*L)[:L]
                a,b=area(bits[:-1]),area(bits)
                assert 0<=a-b<=F(2,period*(L-2*period+1)**2)
                checks+=1
    print('period',period,'area checks',checks,'run identities k=9..80 passed')
