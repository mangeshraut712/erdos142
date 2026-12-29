from fractions import Fraction as Q
from verify import *
C={0,1,6,13,14,17}
total=bad=cost=Q()
for a,b in product([4,5],[8,16]):
    A=C|{a,b}
    p=Q(1 if a==4 else 3,4)*Q(1 if b==8 else 3,4)
    total+=p
    if any(x+z==2*y for x,y,z in combinations(sorted(A),3)):
        assert (a,b)==(4,8)
        bad+=p
        continue
    F=families(A,18,3,3)[2]
    for t,W in F:
        if t==1:continue
        covered=(a if t==3 else 1) in W or {6,13}<=set(W)
        assert covered or (a==4 and t==5 and a in W) or (b==8 and b in W)
    cost+=p*(5+int(a==4)+2*int(b==8))
assert total==1 and bad==Q(1,16)
bound=5+3*Q(1,4)/(1-bad)
assert cost/(1-bad)<=bound<6
print('bad',bad,'conditional',cost/(1-bad),'upper',bound)
