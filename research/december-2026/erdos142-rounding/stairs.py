"""Exact staircase phases and direct enumeration of target triples."""
from itertools import combinations
from fractions import Fraction
def test(h,B,p,x,y,z):
    D=x+z-2*y
    killed=0
    for j in range(B):
        a,b,c=((p*t+j)//B for t in (x,y,z))
        diff=2*(D//h)+a+c-2*b
        if abs(D)>=2*h:assert abs(diff)>2
        if abs(D)==h:
            assert diff*D>0
            killed+=abs(diff)>2
    if abs(D)==h:
        w=Fraction(p*(z-x),2*B)%1
        assert Fraction(killed,B)==min(w,1-w)+Fraction(p*h,2*B)
count=physical=0
for h in (3,5,7,9):
    for B in (h,h+2,2*h,3*h+1):
        for p in range(1,B//h+1):
            for x,z in combinations(range(24),2):
                for y in range(24):
                    if (x+z-2*y)%h==0 and x+z!=2*y:
                        test(h,B,p,x,y,z)
                        count+=1
            for A in combinations(range(13),4):
                if len({x%h for x in A})<4 or any(x+z==2*y for x,y,z in combinations(A,3)):continue
                for j in range(B):
                    X={2*x+h*((p*x+j)//B+i):(x,i) for x in A for i in (0,1)}
                    assert len(X)==8
                    actual=set()
                    for l,m,r in combinations(sorted(X),3):
                        if l+r==2*m:
                            x,y,z=X[l][0],X[m][0],X[r][0]
                            assert abs(x+z-2*y)==h
                            actual.add((min(x,z),y,max(x,z)))
                    expected={(x,y,z) for x,z in combinations(A,2) for y in A if abs(x+z-2*y)==h and abs(2*((x+z-2*y)//h)+(p*x+j)//B+(p*z+j)//B-2*((p*y+j)//B))<=2}
                    assert actual==expected
                    physical+=1
print(count,physical)
