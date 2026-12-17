"""Exact upper volume by triangulating a majorant of the active envelope."""
from new_profile import *
def nodes(knots,sub=0):
    for (r,z),(r1,z1) in zip(knots,knots[1:]):
        step=(r1-r)//sub if sub and (r1-r)%sub==0 else r1-r
        assert (z1-z)*1000*step%(r1-r)==0
        for y in range(r,r1,step):
            yield y,1169*y-324000+1000*z+(z1-z)*1000*(y-r)//(r1-r)
    r,z=knots[-1]
    assert z==0
    for y in range(r,757,4):
        yield y,1169*y-324000
    yield 757,1169*757-324000
def U1000(a):
    # 1e24 times quadratic upper bound for original X / S, entries 1e9
    t,s=a
    return 278692*10**18 + (1404124*s-75628*t)*10**9 + 396183*s*s-50737*s*t+1743*t*t
def tetra(vs):
    assert len(vs)==4
    x=sum(t for t,s in vs)
    y=sum(s for t,s in vs)
    c=278692*16*10**18+(1404124*y-75628*x)*4*10**9+396183*y*y-50737*y*x+1743*x*x
    return sum(U1000(u) for u in vs)+c
def prism(v):
    return sum((a[1][1]-a[0][1])*tetra([u[0] for u in v[:i+1]]+[u[1] for u in v[i:]]) for i,a in enumerate(v) if a[1][1]>a[0][1])
def evaluate(rate,sub=0,dx=2000):
    prev=None
    total=0
    cells=positive=0
    for y,t0 in nodes(KNOTS,sub):
        row=[]
        for k in range(0,112000+1,dx):
            t=t0+k
            d=1414*t-436000000
            hi=max([d]+[-(-(a*1000000+b*1000*y+c*t)//1000) for a,b,c in planes])
            if k==112000:assert hi==d
            assert t>=400000 and d>=120000000
            if hi>d:assert t<=600000 and hi<=450000000
            row.append(((t*1000,d),(t*1000,hi)))
        if prev is not None:
            for i in range(1,len(row)):
                a,b,c,d=prev[i-1],prev[i],row[i-1],row[i]
                for tri in [(a,b,c),(b,c,d)]:
                    cells+=1
                    if all(p==q for p,q in tri):continue
                    assert all(400000000<=p[0]<=600000000 and 120000000<=p[1]<=q[1]<=450000000 for p,q in tri)
                    positive+=1
                    total+=(y-yl)*dx*prism(tri)
        yl=y;prev=row
    den=10**9*2*10**9*60*10**24
    return -(-total*10**15//(den*16*rate)),cells,positive
if __name__=='__main__':
    for sub in [0,5]:
        for dx in [4000,2000,1000]:
            print(sub, dx,evaluate(560678,sub=sub,dx=dx))
