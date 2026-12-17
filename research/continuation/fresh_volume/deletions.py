from fractions import Fraction as F
from pathlib import Path
from math import ceil
from re import findall
import hashlib

assert __debug__
s=Path('../../../output/erdos142_dec13/envelopes.tex').read_text()
s=s[s.index('0&563995&0&-1997298'):s.index('304000&259995&0&-717155')+len('304000&259995&0&-717155')]
rows=findall(r'(-?\d+)&(-?\d+)&(-?\d+)&(-?\d+)',s)
assert len(rows)==31
planes=[tuple(int(y) for y in row[1:]) for row in rows]
print('CE planes',len(planes),hashlib.sha256(str(sorted(planes)).encode()).hexdigest())
assert max(t[2] for t in planes)<1414000
S=10**9
lam=F(562123,10**6)
def d(a): return F('1.414')*a-F('.436')
D=lambda a:max(0,d(a))
t=lambda r,z:F('1.169')*r-F('.324')+z
def H(r,a):
    assert d(a)>0
    return max(0,max(A+B*r+C*a for A,B,C in planes)/F(10**6)-d(a))
knots=[(500,159),(505,151),(520,130),(535,111),(540,105),(555,88),(565,77),(580,61),(600,41),(620,22),(640,4),(645,0)]
edges=[(F(r,1000),t(F(r,1000),F(z,1000))) for r,z in knots+[(r,0) for r in range(649,758,4)]+[(1000,0)]]
for r,a in edges:
    assert F('.4')<a<1
    assert H(r,a+(F('.112') if r<F('.757') else 0))==0
def area(tri):
    (x,y),(u,v),(w,z)=tri
    return abs((u-x)*(z-y)-(v-y)*(w-x))/2
# uniform triangle moments of products of two or three affine factors
def m2(u,v):
    return (sum(u)*sum(v)+sum(a*b for a,b in zip(u,v)))/12
def m3(u,v,w):
    a,b,c=map(sum,(u,v,w))
    return (a*b*c+sum(x*y*c+x*z*b+y*z*a+2*x*y*z for x,y,z in zip(u,v,w)))/60
assert m2([1]*3,[1]*3)==1 and m3([1]*3,[1]*3,[1]*3)==1
def integral(tri):
    h=[F(ceil(S*H(r,a)),S) for r,a in tri]
    aa=[a for r,a in tri]
    ss=[D(a) for a in aa]
    if not max(h): return 0
    assert min(aa)>=F('.4') and max(aa)<=F('.6')
    assert min(ss)>=F('.12') and all(s+b<=F('.45') for b,s in zip(h,ss))
    # substitute s=D+t h, integrate 0<=t<=1, multiplied by h
    hs=m2(h,ss)+m2(h,h)/2
    hss=m3(h,ss,ss)+m3(h,ss,h)+m3(h,h,h)/3
    has=m3(h,aa,ss)+m3(h,aa,h)/2
    return area(tri)*(278692*sum(h)/3+1404124*hs-75628*m2(h,aa)+396183*hss-50737*has+1743*m3(h,aa,aa))/10**6
count=active=total=0
for (r,a),(q,b) in zip(edges,edges[1:-1]):
    for j in range(56):
        x=F(j,500)
        y=F(j+1,500)
        l,u=(r,a+x),(r,a+y)
        m,v=(q,b+x),(q,b+y)
        for tri in ((l,u,m),(m,u,v)):
            I=integral(tri)
            assert I>=0
            total+=I
            count+=1
            active+=I>0
right=ceil(total*S/(16*lam))
print('right',count,active,right,ceil(F('1.16')*right))
assert (count,active,right,ceil(F('1.16')*right))==(4368,2616,103317,119848)
# Gate domain in (v,v-U(b)) decomposed into triangles
v0=F('.0915')
beta=F('.436')/F('1.414')
v3=beta+F('.055')/(F('.65')*F('1.414'))
v1=v0+F('.055')/F('.28')
assert F('.09')<v0<v1<beta<v3<F('.37')
f=lambda v:F('.055')-F('.65')*D(v)
m=lambda v:min(v-v0,f(v)/F('.28'))
total=0
for p,q in ((v0,v1),(v1,beta),(beta,v3)):
    a,b,c,e=(p,0),(q,0),(p,m(p)),(q,m(q))
    for tri in ((a,b,c),(c,b,e)):
        h=[f(v)-F('.28')*delta for v,delta in tri]
        assert min(h)>=0 and all(D(v)+y<=F('.085') for (v,_),y in zip(tri,h))
        P=[F('.29')-F('.07')*v+F('1.56')*D(v) for v,_ in tri]
        total+=area(tri)*(m2(h,P)+F('.78')*m2(h,h))
gate=ceil(total*S*F('1.24')/(32*F('1.169')*lam))
print('gate',gate)
assert gate==16795
