from itertools import product
from collections import Counter
def inspect(n):
    d=[]
    width=0
    for i in range(n):
        d.append(3*width+3*n+4)
        width+=2*d[-1]+3
    points={w:sum((0,a,2*a+3)[j] for a,j in zip(d,w)) for w in product(range(3),repeat=n)}
    c=sorted(points.values())
    assert min(y-x for x,y in zip(c,c[1:]))>=3
    S=set(c)
    for i,y in enumerate(c):
        for x in c[:i]:
            assert not any(2*y-x+r in S for r in range(-2,3))
    for phase in range(3):
        degree=Counter()
        for w in points:
            for i,j in enumerate(w):
                if j!=1 or (points[w]+phase)%3:continue
                tr=[points[w[:i]+(k,)+w[i+1:]] for k in range(3)]
                assert tr[0]+tr[2]-2*tr[1]==3
                x,y,z=[(v+phase)//3 for v in tr]
                assert x+z==2*y
                degree.update(tr)
        assert sum(degree.values())==n*3**(n-1)
        for w,x in points.items():assert degree[x]==w.count((x+phase+1)%3)
    print(n,len(c),width,n*3**(n-2))
for n in range(2,8):inspect(n)
