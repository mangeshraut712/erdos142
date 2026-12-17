from itertools import combinations, product
from math import lcm
assert __debug__
# Test all cuts of small endpoint intervals with rational arithmetic.
count=0
for J in range(1,7):
    K=4**J
    for n in list(range(1,151))+[K-1,K,K+1,2*K,3*K+1]:
        def erased(y):
            return K*y<=n or any((2*4**j-1)*n<=2*K*y<=(4*4**j+1)*n for j in range(J))
        kept=[y for y in range(n) if not erased(y)]
        for t in range(n//(2*K)+1):
            if t>=n:continue
            for z in kept:
                assert (z+t)%2 or erased((z+t)//2)
                assert 2*t-z<0
                count+=1
print('endpoint checks',count)
count=0
for q in range(1,61):
    for d in range(3*q):
        for j in range(3):
            if j==d%3:continue
            pairs=[(u,(2*u-d)%(6*q)) for u in range(j,3*q,3)]
            assert len(set(v for u,v in pairs))==q
            assert all((2*u-v-d)%(3*q)==0 and len({d%3,u%3,v%3})==3 for u,v in pairs)
            count+=len(pairs)
print('residue checks',count)
for D in [3,6,12,30,60]:
    H=D**2
    n=40*D*H**3
    labels=[tuple(10*D*(4*H*H*j+j*j)+j+i*D for i in range(3)) for j in range(H)]
    U=set().union(*labels)
    assert len(U)==3*H and min(U)==0 and max(U)<n
    assert all(all(x%3==j%3 for x in row) for j,row in enumerate(labels))
    if D<=30:
        assert {(x,y,2*y-x) for x in U for y in U if x<y and 2*y-x in U}==set(labels)
    print('spacing labels',H)
def subs(S):
    return [frozenset(c) for j in range(1,len(S)+1) for c in combinations(S,j)]
def add(A,B):
    return {a+b for a in A for b in B}
count=0
for A in subs(range(5)):
    if any(2*x-y in A for x in A for y in A if x!=y):continue
    for B in subs(range(5)):
        sets=subs(B)
        Y=min(sets,key=lambda y:len(add(A,y))/len(y))
        assert all(len(add(A,Y))*len(z)<=len(add(A,z))*len(Y) for z in sets)
        for D in subs(range(5)):
            Z=add(D,Y)
            assert len(add(A,Z))*len(Y)<=len(add(A,Y))*len(Z)
            count+=1
print('sumset inequalities',count)
for q in range(1,61):
    for d in range(3*q):
        j=(d+1)%3
        images={(2*d-v)%(6*q) for v in range(j,6*q,3)}
        assert images==set(range((d+2)%3,6*q,3))
print('midpoint classes passed')
