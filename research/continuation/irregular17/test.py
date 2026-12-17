from itertools import product, combinations
from collections import Counter
assert __debug__
def free(A):
    return all(2*y-x not in A for x in A for y in A if x!=y)
def completions(A,d):
    ep={(2*x-y)%d for x,y in product(A,repeat=2)}
    sums={(x+y)%d for x,y in product(A,repeat=2)}
    return ep,{t for t in range(d) if (2*t)%d in sums}
count=0
for d in range(19,161):
    for w in range(1,(d-1)//18+1):
        t=d//7
        A=set(range(w))
        sets=[{(x+s*t)%d for x in A} for s in (0,1,3)]
        tags={x:i for i,S in enumerate(sets) for x in S}
        assert len(tags)==3*w
        assert all(z not in tags or tags[x]==tags[y]==tags[z] for x,y in product(tags,repeat=2) for z in [(2*y-x)%d])
        ep,mp=completions(A,d)
        assert len(ep)<=3*w-2 and len(mp)<=2*w
        for i in range(3):
            assert sum((i+3*j)%d in ep|mp for j in range(d))<=5*w+8
        count+=1
print('cyclic widths',count)
# Explicit three disjoint label rows from ternary free starts
for d in (90,180,360):
    A={x+5*d*y for x in (0,1,5) if x<d//30 for y in (0,1,3,4)}
    assert free(A)
    labels={(x,x+d,x+2*d) for x in A}
    U=set().union(*labels)
    assert len(U)==3*len(A) and {(x,y,2*y-x) for x in U for y in U if x<y and 2*y-x in U}==labels
    ep,mp=completions(set(range(d//30)),d)
    assert all((2*x-y)%d in ep and ((x+y)%2 or (x+y)//2%d in mp) for x,y in product(U,repeat=2))
    print('explicit labels',d,len(labels))
# Complete deletion-plan enumeration for every nonempty row-internal matching
plans=0
for n in (9,12,15,18):
    E=[(x,x+d,x+2*d) for d in range(1,n) for x in range(n-2*d)]
    I=[e for e in E if (e[1]-e[0])%3==0]
    for l in range(1,n//3+1):
        for labels in combinations(I,l):
            U=set().union(*labels)
            if len(U)!=3*l or sum(set(e)<=U for e in E)!=l:continue
            for i in range(3):
                V=[e for e in labels if e[0]%3!=i]
                for keep in product(*[[set(T) for k in range(3) for T in combinations(e,k)] for e in V]):
                    S=set().union(*keep)
                    assert free(S)
                    plans+=1
                    for p in (0,1):
                        A={x for x in S if x%3==(i+1)%3 and x%2==p}
                        B={x for x in S if x%3==(i+2)%3 and x%2==p}
                        assert all((x+y)//2%3==i and (x+y)//2 not in U for x,y in product(A,B))
print('plans',plans)
shift_cases=0
for n in range(1,12):
    for k in range(1,n+1):
        for T in combinations(range(n),k):
            V=set(T)
            if not free(V):continue
            D={2*v-u-w for u,v,w in product(V,repeat=3)}
            for t in range(1,n+1):
                if {t,-t,2*t,-2*t}.isdisjoint(D):
                    W=V|{x+t for x in V}
                    assert free(W) and len(W)==2*k
                    shift_cases+=1
print('shift cases',shift_cases)
