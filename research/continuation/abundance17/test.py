from itertools import combinations,product
from collections import Counter
assert __debug__
q=2520
Z={1200,1201,1205}
digits=set(range(600))|Z
assert len({x%3 for x in Z})==3
for x,y in product(digits,repeat=2):
    z=(2*y-x)%q
    if z in digits:
        assert x+z==2*y
        if {x,y,z}&Z:assert x==y==z
outs={(2*y-x)%q for x,y in product(Z,repeat=2)}
outs.update(t for t in range(q) if any((2*t-x-y)%q==0 for x,y in product(Z,repeat=2)))
assert len(outs)<=27
print('low tags and exterior residues',len(outs))
D=list(combinations(range(3),2))
P=[{2*a-c+2 for a,c in product(A,B)} for A,B in product(D,repeat=2)]
assert min(len(p|{i+1 for i in r}) for p,r in product(P,repeat=2))==4
assert all(len(p)>=4 or p in ({0,2,4},{2,4,6}) for p in P)
print('all 81 adjacent pattern pairs passed')
for i,j,l in __import__('itertools').permutations(range(3)):
    assert {2*x-y for x,y in product(range(198),repeat=2)}==set(range(-197,395))
    assert max(3*197+j,3*197+l)<=593
    offsets=[2*j-l+3*z for z in range(-199,399)]
    assert min(offsets)>=-599 and max(offsets)<=1198
    assert all(x%3==i for x in offsets)
    assert len(offsets)//8*4==296
assert 296*3>840 and 2**30>3**16
def ternary(m):
    return {sum(d*3**i for i,d in enumerate(ds)) for ds in product(range(2),repeat=m)}
for m in (2,4,6,8,10):
    C=ternary(m)
    L=(3**m-1)//2
    assert max(C)==L and all(2*x-y not in C for x,y in product(C,repeat=2) if x!=y)
    counts=Counter(2*u-v for u,v in product(C,repeat=2) if u!=v)
    for t in range(1,L):
        if t in C:continue
        pairs=sum((t//(9**i))%9 in (2,5) for i in range(m//2))
        assert counts[t]>=2**pairs
    print('ternary positions checked',m,L-1)
# Exact small instance with two sparse labels and one tag label.
# The asymptotic rich coloring is not claimed here.
C=ternary(1)
for d,e in product((0,1,2,591,592,593),repeat=2):
    for z in Z:
        labels=[frozenset(a+3*j for j in range(3)) for a in (d,q+e)]
        labels.append(frozenset(z+j*q for j in range(3)))
        U=frozenset().union(*labels)
        assert {frozenset((x,y,2*y-x)) for x,y in product(U,repeat=2) if x<y and 2*y-x in U}==set(labels)
print('108 small tag separation cases passed')
