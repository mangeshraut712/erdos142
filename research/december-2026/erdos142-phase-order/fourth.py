"""Check forced fourth rows and cubic weights by direct doubled lifts."""
from itertools import permutations, product, combinations
q = 11
H = 15*q
count = long = 0
for hs in permutations((q,3*q,5*q)):
    for signs in product((-1,1), repeat=3):
        a,b,c = [s*h for s,h in zip(signs,hs)]
        for d in range(1,1600,2):
            if d%q==0:
                continue
            x,z=2000,2000+d
            u,v,w=2*x-z+a,2*z-x+b,(x+z-c)//2
            A={x,z,u,v,w}
            assert len({i%q for i in A})==5
            assert all(i+k!=2*j for i,j,k in permutations(A,3))
            h=abs(u+v-2*w)
            assert h==abs(a+b+c) and h<=H
            Y={2*i+t:i for i in A for t in (0,h)}
            assert any(2*j-i in Y and Y[j]==w and {Y[i],Y[2*j-i]}=={u,v}
                       for i,j in combinations(sorted(Y),2))
            assert (2*u+v)*pow(3,-1,q)%q==x%q
            assert (u+2*v)*pow(3,-1,q)%q==z%q
            weight=lambda r:max(0,r-H)**3
            assert 27*weight(d)<=weight(abs(u-v))
            assert all(27*weight(d)<=8*weight(abs(t-w)) for t in (u,v))
            count+=1
            long+=d>H
print(count,long)
