from itertools import product
from collections import Counter
def data(d,q):
    m=3*d**4
    for r,a,b,c,e in product(range(3),*([range(d)]*4)):
        j=a+d*b+d*d*c+d**3*e
        t=1+q*(10*m-3*a-2*d*d*c-6*d**3*e)
        D=2+q*(20*m+2*r+1+6*d*b+2*d*d*c-6*d**3*e)
        yield q*(2*(r+3*j)+1),D,t
for d in (2,3,4,8):
    m=3*d**4
    q=24*3**m.bit_length()+1
    A=set()
    heights=set()
    freq=[Counter() for _ in range(4)]
    for i,(h,D,t) in enumerate(data(d,q)):
        s=sum(((i>>j)&1)*3**j for j in range(i.bit_length()))
        x=8*s
        row=(x,x+t,x+D,x+t+D)
        assert [2*v+(j%2)*h for j,v in enumerate(row)]==[2*x+j*D for j in range(4)]
        heights.add(h)
        for col,v in zip(freq,[D,t,D+t,D-t]):col[v]+=1
        A.update(row)
    assert len({x%q for x in A})==4*m and max(A)<40*m*q
    if d<=3:
        assert all(2*y-x not in A or 3*y-2*x not in A for x in A for y in A if y>x)
    assert len(heights)==m and min(min(col.values()) for col in freq)>=d
    print(d,m,[min(col.values()) for col in freq])
