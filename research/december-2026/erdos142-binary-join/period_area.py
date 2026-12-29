from fractions import Fraction as F
from math import lcm
for m in range(3,56):
    D=lcm(*range(1,m+1))
    grid=sorted({i*(D//j) for j in range(1,m+1) for i in range(j+1)})
    areas={}
    den=2*D
    for a,b in zip(grid,grid[1:]):
        x=a+b
        cuts=sorted({(-i*x)%den for i in range(m+1)}|{den})
        for c,d in zip(cuts,cuts[1:]):
            w=bytes((i*x+c)//den for i in range(m+1))
            if w[-1] in (0,m):continue
            areas[w]=areas.get(w,0)+(b-a)*(d-c)
    byq={}
    for w,t in areas.items():
        p=next(q for q in range(2,m+1) if all(w[i+q]-w[i]==w[q] for i in range(m+1-q)))
        byq[p]=max(t,byq.get(p,0))
    def value(q):return F(byq.get(q,0),D**2)
    top=max(value(q) for q in byq if q>2)
    assert m<14 or (value(3)==top and all(value(q)<top for q in byq if q>3))
    if m>=14:
        assert top==max(F(1,9)*(F(1,m-u-(m-v)%3)+F(1,m-v-(m-u)%3)) for u in range(3) for v in range(3) if u!=v)
    print(m,len(areas),top,[q for q in byq if q>2 and value(q)==top])
