from fractions import Fraction as F
from itertools import combinations
from math import ceil
assert __debug__
# Independent small ranks by testing all k-subsets for equal consecutive gaps.
def exact(k,n):
    bad=[]
    for T in combinations(range(n),k):
        if len(set(b-a for a,b in zip(T,T[1:])))==1:
            bad.append(sum(1<<x for x in T))
    r=[0]*(n+1)
    for a in range(1,1<<n):
        l=a.bit_length()
        if a.bit_count()>r[l] and all(a&w!=w for w in bad): r[l]=a.bit_count()
    for i in range(n):r[i+1]=max(r[i+1],r[i])
    return r
total=0
for k in range(3,8):
    r=exact(k,18)
    for m in range(1,19):
        for l in range(1,19):
            for t in range(1,14):
                assert 2**(t+1)*r[l]*m<=(3**(t+1)*l+m)*r[m]
                total+=1
            if l<=m:
                for d in range(3,15):
                    assert r[l]**d*m**(d-2)<=(d*4**(d-1)*r[m])**d*l**(d-2)
print('exact affine rank inequalities',total)
for b in range(-500,501):
    assert F(2)**(1+b)<=F(3)**b+1
for d in range(3,35):
    for a in (1,2,3,4,7,10,100,10000):
        # Check the difficult right endpoint just before the digit alphabet grows
        v=(2*(a+1))**d-1
        assert (4*a)**d>=v
        assert a**d*d >= (1+d*(a-1)**2)*a**(d-2)
assert (64-F(729,20))*60==1653
assert (64-F(729,20))*F(2,3)==F(551,30)
assert (25+F(729,20))/64==F(1229,1280)
assert max((2**u-F(3**u,20),u) for u in range(2,31))==(F(551,20),6)
# Counterexample to charging all short rows only proportional to their length.
U={0,1,2,5,6,7}
assert [T for T in combinations(sorted(U),3) if T[0]+T[2]==2*T[1]]==[(0,1,2),(5,6,7)]
assert exact(3,8)[8]==4
assert F(2*3,3*4)>F(3,8)
print('constants and negative test passed')
