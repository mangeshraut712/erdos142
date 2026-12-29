"""Equal residue histograms and old edges, opposite repair decisions.
Explicit finite packing witnesses. No assertion of global optimality."""
from random import Random
from itertools import product
from collections import Counter
from math import isqrt,lcm
P=257
b=59051
N=5*b*P
v=3
rng=Random(142118)
A=[sum(x*9**i for i,x in enumerate(w)) for w in product([0,1,3,4],repeat=5)]
assert max(A)*2<b and all(b%i for i in range(2,isqrt(b)+1))
def draw():
    u=rng.randrange(1,b);a=rng.randrange(b)
    print('affine',u,a)
    return [(a+u*x)%b for x in A]
X,Y,Z=draw(),draw(),draw()
def sites(X,Y):
    return {P*x+a+i for w,a in ((X,0),(Y,10)) for j,x in enumerate(w) for i in range(3 if j<48 else 1)}
B=sites(X,Y)
targets=[226+256*i for i in range(6)]
chosen=[]
proof={h:[] for h in targets}
available={h:(set(X[48:]),set(Y[48:])) for h in targets}
for z in Z:
    for h in targets:
        U,V=available[h]
        if sum(2*y-z+h in U for y in V)<2*v:break
    else:
        chosen.append(z)
        for h in targets:
            U,V=available[h]
            pairs=sorted((2*y-z+h,y) for y in V if 2*y-z+h in U)[:2*v]
            for x,y in pairs:
                U.remove(x);V.remove(y);proof[h].append((P*x,P*y+10,P*z+50))
        if len(chosen)==32:break
print('centers',len(chosen),chosen)
assert len(chosen)==32
step=lcm(*range(1,13))
jump=(3*b+step-1)//step*step
assert 3*b<=jump<4*b
def model(num):
    return B|{P*(z+(jump if i>=num else 0))+50 for i,z in enumerate(chosen)}
def ordinary(S):
    return {(x,y,2*y-x) for x in S for y in S if x<y and 2*y-x in S}
def stats(S):
    return [Counter(x%p for x in S) for p in [*range(2,13),P]]
assert stats(model(16))==stats(model(32))
E=ordinary(B)
assert len(E)==96
degree=Counter(x for w in E for x in w)
assert max(degree.values())<=v//2
print('old',len(B),len(E),'jump',jump,'N',N)
for n in [16,32]:
    S=model(n)
    assert ordinary(S)==E and min(S)>=0 and max(S)<N
    F={P*z+50 for z in chosen[:n]}
    raw=[]
    for h in targets:
        t=30+P*h
        dual=proof[h][:2*v*n]
        assert len(dual)==2*v*n and len(set(dual))==len(dual)
        assert len({x for w in dual for x in w[:2]})==2*len(dual)
        assert not {x for w in dual for x in w}&degree.keys()
        assert all(x+z-2*y==t and len(set((x,y,z)))==3 and {x,y,z}<=S for x,y,z in dual)
        assert Counter(z for x,y,z in dual)==Counter({z:2*v for z in F})
        # Whole signed count by endpoints and centre, no residue assumption.
        H={(x,y,z) for y in S for x in S for z in (2*y-x-t,2*y-x+t) if x<z and z in S and y!=x and y!=z}
        assert all({x,y,z}&F for x,y,z in H)
        assert all((x,y,z) in H or (z,y,x) in H for x,y,z in dual)
        assert all(len({x,y,z}&degree.keys())<2 or not any(len(set(w)&{x,y,z})>=2 for w in E) for x,y,z in H)
        raw.append(len(H))
    print('sets',len(S),'near centers',n,'minimum',n*v,'raw',raw)
    assert min(raw)>=134
assert ordinary(model(32)|{P*Z[-1]+50})==E and Z[-1] not in chosen
print('failed full optimality by insertion',P*Z[-1]+50)
