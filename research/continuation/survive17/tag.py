from explore import C
from math import gcd
def check(X,Y,q):
    m=min(sum((2*j-x-u)%q in X for j in Y) for u in range(q) for x in [0])
    if m<2:return False
    for u in range(q):
        V={min(X)};S={(2*y+u)%q for y in Y}
        while True:
            W=V|{s-j if s>=j else s+q-j for j in V for s in S if (s-j)%q in X}
            if V==W:break
            V=W
        if V!=X:return False
    return True
for j in range(3,8):
 q=3**j
 X=set(C(j))
 for a in range(2,q//2):
    if gcd(a,q)>1:continue
    Y={a*x%q for x in X}
    if check(X,Y,q) and check(Y,X,q):
        print(j,q,a,flush=True);quit()
 print('failed',j,flush=True)
