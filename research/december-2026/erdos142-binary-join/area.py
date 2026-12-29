from fractions import Fraction as F
for m in range(2,41):
    grid=sorted({F(i,j) for j in range(1,m+1) for i in range(j+1)})
    areas={}
    for a,b in zip(grid,grid[1:]):
        x=(a+b)/2
        # Over this Farey interval the order of all intercepts is fixed.
        cuts=sorted({(-i*x)%1 for i in range(m+1)}|{F(1)})
        for c,d in zip(cuts,cuts[1:]):
            y=(c+d)/2
            w=tuple(int(i*x+y) for i in range(m+1))
            if w[-1] in (0,m): continue
            areas[w]=areas.get(w,0)+2*(b-a)*(d-c)
    odd=F(1,4)*(F(1,m)+F(1,m-2)) if m%2 else F(1,2*(m-1))
    other=F(0)
    for w,mass in areas.items():
        if all(w[i+2]-w[i]==1 for i in range(m-1)): assert mass==odd
        else:
            other=max(other,mass)
            if m>8: assert mass<=F(1,4*(m-8))
    print(m,len(areas),odd,other)
