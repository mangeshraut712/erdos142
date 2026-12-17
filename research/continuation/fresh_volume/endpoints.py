"""Recompute sufficient margins at mu. Requires a separate ordinary cell certificate."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
from itertools import accumulate
from math import ceil
assert __debug__
S=10**9
D=10**6
R=802533767
m=562123001
M=R*S//m
digest='c66100c93da1e10d3b763da3a3c18c734adb26a86d039604f8a61b811f6d3659'
data=Path('../checkpoints/blobs/'+digest).read_bytes()
assert sha256(data).hexdigest()==digest
rows=[list(map(int,r.split())) for r in data.splitlines()]
Z=rows[201]
# Integrate w(t) (y-t)_+ in millionth abscissae, times 2.
def ramp(start,width,values):
    masses=list(accumulate((2*width*w for w in values),initial=0))
    offsets=list(accumulate((width**2*(2*i+1)*w for i,w in enumerate(values)),initial=0))
    def integral(y):
        q=max(0,y-start)
        k=min(len(values),q//width)
        extra=(q-k*width)**2*values[k] if k<len(values) else 0
        return q*masses[k]-offsets[k]+extra
    return integral
G=ramp(0,500,list(map(int,Path('G.txt').read_text().split())))
B=ramp(D,2000,list(map(int,Path('D.txt').read_text().split())))
def H(q):
    x=max(0,q-443000)
    return x*x*(9657000+3*x)
def N(r,u):
    if u>=0:return 0
    assert u%2==0
    z=510000-100*r
    t=z+3*u//2
    return (H(z)-H(t))//33780000000+(G(z)-G(t))//3378000000
def I(y): # input 10 times profile, one-sided split at one
    pref=[0]
    for i in range(3001):
        if i!=1000: pref.append(pref[-1]+(y[i]+y[i+1])*10**6)
    def primitive(q):
        j,k=divmod(q,1000)
        a=pref[j]
        if k:
            i=j+int(j>=1000)
            a+=2000*y[i]*k+(y[i+1]-y[i])*k*k
        return a//20000000000
    return primitive
def low(it,u,g=0):
    A=max(0,u-D)
    return 2*(it(min(u,D))-it(A+g)-1+M*A//D)
def offset(h):
    if h>=114000:return 0
    p=max(h,0)
    return ((228000-h-p)*(M-1249000000)+215*((228000-h)**2-p*p)+D-1)//D
def high(it,r,u):
    base=it(3*D)-it(max(u,0))-1
    z=510000-100*r
    loss=(B(z+1500000)-B(z+3*min(u,D)//2)+3*S-1)//(3*S)
    return base+N(r,u)-loss
xmin=zmin=(10**25,None,None)
for k in range(3002):
    hi=k>1000
    r=k-2001 if hi else k
    a,b=divmod(1000+r,10)
    y=[(10-b)*v+b*w for v,w in zip(rows[a],rows[min(200,a+1)])]
    it=I(y)
    for i in range(201):
        u=510000+1500*r-1000*(i-100)
        if hi: x=high(it,r,u)
        else:
            x=low(it,min(2*D,u))-offset(2*D-u)+2*N(r,u-D)
            if abs(u-D)<=2500: x-=460000
        xmin=min(xmin,(S*x-4*m*rows[i][k],i,k))
    u=564000+1414*r
    z=high(it,r,u) if hi else low(it,u)
    zmin=min(zmin,(S*z-4*m*Z[k],0,k))
print('profile floor margins, row and split column',[(v//(4*S),i,k) for v,i,k in (xmin,zmin)])
assert xmin[0]>=742*4*S and zmin[0]>=830*4*S
knots=[(500,159),(505,151),(520,130),(535,111),(540,105),(555,88),(565,77),(580,61),(600,41),(620,22),(640,4),(645,0),(1000,0)]
it=I([10*x for x in Z])
def scalar(r,part):
    u=676000+1169*r
    if part==2:return it(3*D)-it(max(u,0))-1
    if part==0:
        b=min((1000*(y-r)+2*r*z)*1000//(y+r) for y,z in knots[:-1])
        return low(it,u)+it(min(D,u-D+b))-it(max(0,u-D))-1
    for (x,y),(a,b) in zip(knots,knots[1:]):
        if x<=r<=a:
            g=ceil(F(1000*((a-r)*y+(r-x)*b),a-x))
            return low(it,u,g)
    assert False
base=0
for p,(l,h) in enumerate(((0,500),(500,1000),(-1000,1000))):
    base+=sum((1 if r in (l,h) else 2)*scalar(r,p) for r in range(l,h+1))
base//=32000
total=base+663671+233250+7*88045-119848-16795
print('scalar ordinary, total and floor margin conditional on ordinary cells',base,total,(total*S-m*R)//S)
assert total*S-m*R>=901*S
