from collections import Counter
c=Counter()
for k in range(5,14):
 for q in range(1,32,2):
    for step in range(1,81):
        if step%4==0:continue
        for start in range(4):
            E=[start+j*step for j in range(k)]
            if step%2 and (step+q)%4:E.reverse()
            D=E[1]-E[0]
            J=[(-y*pow(q,-1,4))%4 for y in E]
            X=[(y-j*q)//2 for y,j in zip(E,J)]
            if step%2:
                a=(D-q)//2
                ok=False
                for i in range(k-2):
                    x=X[i]
                    if X[i:i+3]!=[x,x+a,x+2*a]:continue
                    if x%2==0 and i>0 and X[i-1]==x-a-2*q:ok=True
                    if x%2==1 and i+3<k and X[i+3]==x+3*a+2*q:ok=True
                assert ok
                if k>=7:
                    i=J.index(0)
                    assert X[i:i+4]==[X[i]+j*a for j in range(4)]
                    assert i>0 or i+4<k
                c['odd']+=1
            else:
                x=X[0]
                assert X[:5:2]==[x,x+D,x+2*D]
                assert X[1] in [x+D//2-q,x+D//2+q]
                assert J[0]==J[2]==J[4]
                c['even']+=1
print(c)
from random import Random
rng=Random(142)
def aps(A,k):
    for x in A:
        for y in A:
            if y>x and all(x+j*(y-x) in A for j in range(2,k)):yield x,y-x
tot=Counter()
for k in (5,6,7):
 for trial in range(400):
    p=17
    A={x+p*rng.randrange(4) for x in range(p)}
    if any(aps(A,k)):continue
    P={x for x in A if rng.randrange(9)==0}
    E=O=cost=0
    payments={q:set() for q in (p,3*p,5*p)}
    for x,d in aps(A-P,3):
        if d%4==0:continue
        if d%2:O+=1
        else:E+=1
        for q,S in payments.items():
            if d%2:
                for y,a in [(x,d),(x+2*d,-d)]:
                    if (y-a-2*q if y%2==0 else y+3*a+2*q) in A:
                        S.add(2*y+q*(y%2))
            else:
                for sign in [-1,1]:
                    if x+d//2+sign*q in A:S.add(2*x+q*(x%2+2*(sign==1)))
    assert sum(map(len,payments.values()))<=E+2*O
    for q,S in payments.items():
        T={2*x+q*(x%2+2*i) for x in A-P for i in range(2)}
        tot['aps']+=len(list(aps(T,k)))
        assert not any(aps(T-S,k))
        tot['cases']+=1
print(tot)
