from itertools import combinations
from collections import Counter
c=Counter()
def aps(T,k):
    for a,b in combinations(sorted(T),2):
        e=tuple(a+i*(b-a) for i in range(k))
        if all(y in T for y in e): yield e
def free(T,k):return not any(aps(T,k))
def rank(n,k):
    for j in range(n,0,-1):
        if any(free(T,k) for T in combinations(range(n),j)):return j
for k in (3,4,5):
    for n in range(4,8):
        g=rank(n,k);r=rank(2*n,k)
        for A in combinations(range(n),g):
            if not free(A,k):continue
            for t in (2,4,6):
                for h in range(1,t,2):
                    V={x for x in A if 2*(x+t*(x%2))+h<2*n}
                    T={2*(x+t*(x%2))+j:x for x in V for j in [0,h]}
                    assert len(T)==2*len(V)
                    for E in aps(T,k):
                        if len({T[w] for w in E})<k:
                            d=E[1]-E[0]
                            assert h%d==0 and h//d<k and (h//d)%2 and abs(T[E[2]]-T[E[0]]) in (t+d,t-d)
                        for i in range(k-2):
                            x,y,z=[T[w] for w in E[i:i+3]]
                            d=abs(x+z-2*y)
                            assert d in ({2*t} if (E[1]-E[0])%2==0 else {t-h,t+h})
                            c[d]+=1
                            if len({x,y,z})<3:
                                assert abs(x-z)==d and d%2==1
                                c['repeated']+=1
                    c['tests']+=1
print(c)
