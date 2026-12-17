from itertools import product,combinations
from math import gcd,lcm
from collections import Counter
assert __debug__
# Separate direct literal lists and polynomial support method
tables=[
([(0,1,2,6,7,8),(0,1,2,7,8,9),(0,1,4,5,8,9),(0,1,5,6,10,11)],(0,1,3,7,8)),
([(0,1,2,8,9,10),(0,1,2,9,10,11)],(0,1,3,4,9,10)),
([(0,1,3,9,10,12),(0,1,3,9,11,12),(0,1,3,10,12,13),(0,1,3,11,12,14),(0,1,3,11,13,14)],(0,1,3,4,9,10,12))]
def support(A,B,C):
    mask=1
    for L in [A,[32-2*b for b in B],C]:
        M=0
        for x in L:M|=mask<<x
        mask=M
    return mask
for L,P in tables:
    need=support(P,P,P)
    common=(1<<65)-1
    for X in product(L,repeat=3):common&=support(*X)
    assert common&need==need
    print('common support',common.bit_count(),'required',need.bit_count())
def shell(d,a):
    B=2**(d+32)
    shells={}
    for v in product(range(a),repeat=d):
        shells.setdefault(sum(x*x for x in v),[]).append(sum(x*B**i for i,x in enumerate(v)))
    return max(shells.values(),key=len),B**d
def witness(d,a,D,b):
    A,H=shell(d,a);R,t=shell(D,b)
    L=60*lcm(*range(1,d+1)); W=64*H; M=3*W; V=16*L*t; P=16*V*M
    E={(P*y+V*x+r,V*(W+x)) for y,x,r in product(R,A,R)}
    U={x+i*q for x,q in E for i in range(3)}
    assert len(U)==3*len(A)*len(R)**2 and max(U)<P*t
    assert len(E)==len(A)*len(R)**2
    assert set(Counter(q for x,q in E).values())=={len(R)**2}
    # Recover all solutions directly by interpolating the middle site
    count=0
    for x,z in combinations(sorted(U),2):
        for h in range(2,15):
            if (z-x)%h: continue
            for v in range(1,h):
                if gcd(v,h)>1:continue
                y=x+(z-x)//h*v
                if y in U:
                    assert h==2 and (x,y-x) in E
                    count+=1
    assert count==len(E)
    print('sites, steps, multiplicities, allowed relations',len(U),len(A),len(R)**2,count)
witness(2,4,2,4)
witness(3,4,2,4)
witness(3,8,2,4)
