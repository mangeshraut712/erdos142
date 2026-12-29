from math import gcd
from fractions import Fraction as F
def dist(x):
    return abs(x-round(x))
tests=0
for m in (1,2,3,5,9):
    beta=F(1,50)
    for j in range(251):
        x=F(j,251)
        for q in range(1,82,2):
            exact=all(dist(x*q*u)<=beta for u in range(1,2*m,2))
            assert exact==(dist(x*q)<=beta/(2*m-1))
            tests+=1
print('equivalences',tests)
for Q,m in ((10000,3),(30000,7),(60000,13)):
    alpha=F(104729,239531)
    ans=[]
    for q in range(Q,2*Q):
        if gcd(q,6)!=1:continue
        r=round(q*alpha)
        if abs(q*alpha-r)<=beta/(2*m-1) and gcd(q,r)==1:ans.append(q)
    H={q*u for q in ans for u in range(1,2*m,2)}
    assert len(H)==len(ans)*m
    assert all(dist(h*alpha)<=beta for h in H)
    assert len(ans)<=1+8*Q*beta/(2*m-1)
    print(Q,m,len(ans),len(H))
