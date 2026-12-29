"""Check the two signed insertion families using exact covers and ranks."""
from itertools import combinations
def subsets(X):
    return [set(t) for j in range(len(X)+1) for t in combinations(X,j)]
def aps(X):
    return [(x,(x+z)//2,z) for x,z in combinations(sorted(X),2) if (x+z)%2==0 and (x+z)//2 in X]
def tau(rows):
    return next(len(C) for C in subsets(set().union(*rows)) if all(C&e for e in rows))
def check(A,h,g):
    E=[(x,y,z,(x+z-2*y)//h) for x,z in combinations(sorted(A),2) for y in A if abs(x+z-2*y)==h]
    if not E:return
    slots=[(v,j) for x,y,z,s in E for v,j in [(x,s),(z,s),(y,-s)]]
    if len(slots)!=len(set(slots)):return
    P={i:{v for x,y,z,s in E if s==i for v in (x,z)} for i in (-1,1)}
    D=P[1]&P[-1]
    best=0
    for i in [1,-1]:
        U=P[i]-D
        I=max((X for X in subsets(U) if not any(s==i and y in X and ({x,z}&X) for x,y,z,s in E)),key=len)
        assert 3*len(I)>=len(U)
        for S in (I,D):
            H={y for x,y,z,s in E if s==-i and {x,z}&S}
            B=A-H
            W={v+i*h for v in S}
            assert not B&W
            edges=[]
            for x,y,z in aps(B|W):
                assert (x in W)==(z in W)!=(y in W)
                a,b,c=[v-i*h if v in W else v for v in (x,y,z)]
                assert a+c-2*b==2*i*h*(1 if y in W else -1)
                edges.append({x,y,z})
            cost=tau(edges)
            assert cost>=len(S)-len(H)-(g-len(A))
            best=max(best,cost)
    assert 8*(best+g-len(A))>=len(E)
    return len(E),len(D),best
# Enumerate free subsets by increasing last site, pruning an extension
# whenever the new largest site completes a triple.
def free(X,n):
    yield X
    for v in range(max(X,default=-1)+1,n):
        if not any(2*y-v in X for y in X):
            yield from free(X|{v},n)
def ranks(n):
    R=[0]
    for m in range(1,n+1):
        def extend(X,start):
            if len(X)>R[-1]:return True
            for v in range(start,m):
                if len(X)+R[m-v] <= R[-1] and v>0:return False
                if not any(2*y-v in X for y in X) and extend(X|{v},v+1):return True
            return False
        R.append(R[-1]+int(extend({0},1)))
    return R
R=ranks(38)
for n in range(7,21):
    F=list(free(set(),n))
    assert max(map(len,F))==R[n]
    tests=[]
    for A in F:
        for h in range(3,10,2):
            if len({v%h for v in A})==len(A):
                result=check(A,h,R[n+2*h])
                if result:tests.append(result)
    print(n,len(tests),sum(bool(b) for _,b,_ in tests),sum(bool(c) for _,_,c in tests))
