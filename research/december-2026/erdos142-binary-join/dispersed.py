from itertools import product,combinations
from collections import defaultdict
B=3
P=(2*B)**4
D=8*P
T=(0,1,3,4)
q=150001
assert 3*D*5<2*q and 2*D*5<q
def site(u,i,x):
    r=8*u+i
    for j in x:r=r*2*B+j
    return r+q*(sum(j*j for j in x)+(i==2))
A={site(u,i,x) for u,i,x in product(T,range(3),product(range(B),repeat=4))}
assert len(A)==len(T)*3*B**4==len({a%q for a in A})
assert all(a==b or 2*b-a not in A for a in A for b in A)
pairs=set()
for t in range(5):
    v=tuple(int(j<t) for j in range(4))
    h=q*(2*t+1)
    for u in T:
        a,b,c=[site(u,i,[1+(i-1)*z for z in v]) for i in range(3)]
        assert a+c-2*b==h
        for p in combinations((a,b,c),2):
            assert p not in pairs
            pairs.add(p)
tests=0
for a in (1,7,101,1279):
    for w in (100,501,2500,6000):
        b=q//(8*w)
        labels=[3*w*i for i in T if i<b]
        buckets=defaultdict(list)
        for x in A:buckets[(a*x%q)//w].append(x%q)
        for X in buckets.values():
            rows=defaultdict(set)
            for l,r in product(labels,X):
                z=r+(-l*pow(a,-1,q))%q
                j,i=divmod(z,D)
                assert j not in rows[i]
                rows[i].add(j)
            for row in rows.values():
                assert all(2*y-x not in row for x,y in combinations(sorted(row),2))
            tests+=1
print(len(A),'sites,',len(pairs),'distinct pairs,',tests,'band checks')
