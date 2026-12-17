from itertools import product,combinations
from math import gcd
from collections import Counter
assert __debug__
def pairs(types):
    return [tuple(sorted(b*i+t*j for i in range(3) for j in range(2))) for b,t in types]
L1=pairs([(1,6),(1,7),(4,1),(5,1)])
L2=pairs([(1,8),(1,9)])
L3=[(0,1,3,9,10,12),(0,1,3,9,11,12),(0,1,3,10,12,13),(0,1,3,11,12,14),(0,1,3,11,13,14)]
P1=(0,1,3,7,8)
P2=(0,1,3,4,9,10)
P3=(0,1,3,4,9,10,12)
def triples(U):
    return [(a,b,c) for a,b,c in combinations(sorted(U),3) if a+c==2*b]
def joined(shapes,X):
    return [a+x for F,x in zip(shapes,X) for a in F]
def verify(L,P,num,full):
    assert not triples(P)
    for A in L:
        assert len(set(A))==len(A) and max(A)>=max(P)
        assert len(triples(A))==num
        assert len(set().union(*triples(A)))==3*num
    vals=set(range(-2*max(P),2*max(P)+1)) if full else {a-2*b+c for a,b,c in product(P,repeat=3)}
    count=0
    for A,B,C in product(L,repeat=3):
        for v in vals:
            assert any(v-a+2*b in C for a,b in product(A,B))
            count+=1
    print('mixed triples, values checked',len(L)**3,count)
    # Test three different anchors, overlapping spans allowed.
    S=set(P)
    tests=0
    for A,B,C in product(L,repeat=3):
        for y in range(1,42):
            for z in (*range(y+1,68),2*y+31,2*y+56):
                if set(A).intersection(y+b for b in B):continue
                T=joined([A,B,C],[0,y,z])
                if len(set(T))<len(T):continue
                U=set(T)
                if sum(2*b-a in U for a,b in combinations(sorted(T),2))!=3*num:continue
                V=joined([P]*3,[0,y,z])
                assert len(set(V))==len(V) and not triples(V)
                tests+=1
    print('admissible placements',tests)
if __name__=='__main__':
    verify(L1,P1,2,True)
    verify(L2,P2,2,True)
    verify(L3,P3,0,False)
    X=[0,36,59]
    T=joined([L2[0],L1[-1],L2[0]],X)
    V=joined([P2]*3,X)
    assert len(set(T))==18 and len(triples(T))==6
    assert (3,36,69) in triples(V)
    print('mixed failure reproduced',triples(V))
