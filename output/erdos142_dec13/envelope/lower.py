"""Rational subsolution for a family of torus blocks. No floating point."""
import json
import sys
from pathlib import Path
from fractions import Fraction as F
import numpy as np

if not __debug__:
    sys.exit("Keep assertions enabled.")

N, J, BASE = 1000, 100, 10**9
D = N//J
UNIT = 10**6
RATE = 560674
STEPS = 40
CUTS = [(492,1497,-80), (564,1414,0), (676,1169,0)]
NODES = [(500,156), (567,74), (643,0)]
grid = np.arange(N+1, dtype=np.int64)
high = np.arange(-N,N+1, dtype=np.int64)
states = np.arange(-J,J+1,dtype=np.int64)[:,None]

def cut(k):
    b,m,p = CUTS[k]
    a = b*N + (p*D*states if k < 2 else 0)
    return np.minimum(a + m*grid, 2*UNIT), np.maximum(0,a+m*high)

def geometry():
    u,_ = cut(2)
    g = np.zeros_like(grid)
    W = np.full_like(grid[:501], UNIT)
    i = grid[:501]
    for y,z in NODES:
        W = np.minimum(W, (UNIT*(y-i)+2000*z*i)//(y+i))
    for (y,z),(v,h) in zip(NODES,NODES[1:]):
        s = grid[y:v]
        g[y:v] = (N*((v-s)*z+(s-y)*h)+v-y-1)//(v-y)
    assert W.min()>0 and (u[:501]-UNIT+W).min()>0
    return g, W

def primitive(X):
    # X has two values at 1. Each adjacent pair here spans one grid interval.
    left = np.concatenate([X[:,:N],X[:,N+1:-1]],axis=1)
    right = np.concatenate([X[:,1:N+1],X[:,N+2:]],axis=1)
    assert left.shape == right.shape == (2*J+1,3*N)
    pref = np.c_[np.zeros(len(X),dtype=np.int64),(left+right).cumsum(axis=1)]
    def F(r,x):
        # Input r uses units 1/N, x uses units 1/UNIT.
        j = np.minimum((r+N)//D,2*J-1)
        h = r+N-j*D
        i = np.minimum(x//N,3*N-1)
        z = x-i*N
        assert 0 <= x.min() and x.max() <= 3*UNIT
        def mix(Y):
            return (D-h)*Y[j,i]+h*Y[j+1,i]
        last = z*((2*N-z)*mix(left)+z*mix(right))//UNIT
        return (mix(pref)+last)//(2*N*D)
    return F

def ordinary(F,M,plan):
    u,d=plan
    L=F(grid,np.minimum(u,UNIT))-F(grid,np.maximum(u-UNIT,0))-1
    L+=M*np.maximum(u-UNIT,0)//UNIT
    H=F(high,np.array(3*UNIT,dtype=np.int64))-F(high,d)-1
    return np.concatenate([2*L,H],axis=1)

def integral(x):
    return int(2*x.sum()-x[0]-x[-1])

def mass(F,M,plan,G,W):
    u,d=plan
    a=np.maximum(0,u-UNIT)
    b=np.minimum(UNIT,u)
    lo=F(grid,a+G)
    assert np.all(a+G<=b)
    L=F(grid,b)-lo-1+M*a//UNIT
    mid=F(grid[500:501],a[500:501])[0]
    piece=L[:501].copy()
    piece[500]+=lo[500]-mid
    H=F(high,np.array(3*UNIT,dtype=np.int64))-F(high,d)-1
    top=np.minimum(UNIT,u[:501]-UNIT+W)
    assert np.all(top>=a[:501])
    add=F(grid[:501],top)-F(grid[:501],a[:501])-1
    return (2*(integral(piece)+integral(L[500:]))+integral(H)+integral(add))//(32*N)

def stats(X,M):
    s1, s2, s0 = X[:,N],X[:,N+1],X[:,0]
    assert X.max() <= 2*BASE and X.min() > 0
    assert np.all(s0+s1>=M) and np.all(s1<=M) and np.all(s1<=s2)
    dw = max(int(abs(np.diff(Y,axis=1)).max()) for Y in (X[:,:N+1],X[:,N+1:]))*N
    dv = int(abs(np.diff(X,axis=0)).max())*J
    assert dw <= 17*BASE//10 and 10*dv <= BASE
    return [int(X.min()),int(X.max()),int(X.sum()),dw,dv]


KNOTS=json.loads(Path(__file__).with_name("planes.json").read_text())
AUX=10000
def extra_cells():
    assert N==1000 and J==100 and AUX%N==0 and UNIT%AUX==0
    n=AUX
    u=UNIT//n
    stride=n//N
    height=n//J
    assert N%J==0 and n%N==0
    weights=np.zeros((J//2+1,N+1),dtype=np.int64)
    total=add=0
    for start in range(0,n//2,height):
        count=np.zeros((height,n+1),dtype=np.int64)
        t,r=np.ogrid[start:min(n//2,start+height),:n//2]
        good=t*1000>=1169*(r+1)-324*n
        top=564*N+(N*1414*(t+1)+n-1)//n
        lo=np.maximum(0,(top-UNIT+2+u-1)//u)
        best=np.zeros_like(good,dtype=np.int64)
        def panel(fs):
            ans=np.maximum(0,(1414000*t)//n-436000)
            for a,b,c in fs:
                assert b>=0
                ans=np.maximum(ans,a+(b*r+c*(t+(c<0)))//n)
            return ans-1
        base=A=panel(KNOTS[0][1])
        for (g,_),(h,ps) in zip(KNOTS,KNOTS[1:]):
            B=panel(ps)
            d=2*(h-g)
            assert d>0 and (A-B).max()<d
            drop=np.maximum(0,A-B)
            high=np.maximum(A,B)
            cut=(d*high-drop*(top+2-2*g))//(d-drop)
            trial=np.minimum(high,cut)//u
            best=np.maximum(best,np.where(top+2-trial*u<=2*h,trial,0))
            A=B
        # For the extension to Q use W at the left, U at the right.
        # Test each possible upper bound after clearing the denominator.
        above=np.full_like(good,False,dtype=bool)
        for y,z in NODES:
            above|=(1000*t+324*n-1169*(r+1))*(y*n+1000*r)>=1000*n*(y*n-1000*r+2*r*z)
        for mul,hi in [(1,np.where(good,best,0)),(2,np.where(above&good,base//u,0))]:
            assert hi.max()<n and lo.max()<n
            j,i=np.where(hi>lo)
            np.add.at(count,(j,lo[j,0]),mul)
            np.add.at(count,(j,hi[j,i]),-mul)
            num=int(np.maximum(0,hi-lo).sum())
            total+=mul*num
            if mul==2:add+=num
        np.cumsum(count,axis=1,out=count)
        vals=count[:,:n].reshape(height,N,stride)
        assert np.all(count>=0) and count.max()<=3*n//2
        uu=2*np.arange(height,dtype=np.int64)+1
        v=2*np.arange(stride,dtype=np.int64)+1
        for i,ui in enumerate([2*height-uu,uu]):
            for j,vj in enumerate([2*stride-v,v]):
                weights[start//height+i,j:N+j]+=ui@(vals@vj)
    assert weights.min()>=0 and int(weights.sum())==total*4*stride*height
    return weights,total-2*add,add

def extra_mass(X,weights):
    # Unbounded integer dot product to avoid overflow.
    scale=4*(AUX//N)*(AUX//J)
    dot=sum(int(x)*int(y) for x,y in zip(X[J:J+J//2+1,:N+1].flat,weights.flat))
    return dot*UNIT//(64*AUX**3*RATE*scale)

def charge(X=None):
    # Weight for both t lifts and both s lifts omitted from the low set.
    t=np.arange(40,61,dtype=np.int64)[:,None]
    r=np.arange(120,451,dtype=np.int64)[None,:]
    if X is not None:
        assert np.all(X[J+40:J+61,120:451]<=263000000-750000*t+1590000*r)
    def section(p):
        w,z,u=[F(x,1000) for x in p]
        a=F(1169,1000)*w-F(324,1000)+z
        c=F(1568,1000)
        assert F(4,10)<=a<=a+u/c<=F(6,10)
        def line(x):return F(1414,1000)*x-F(436,1000)
        assert line(a)>=F(12,100) and line(a)+u<=F(45,100)
        v=a+u/(3*c)
        s=line(v)+u/3
        return u*u/(2*c)*(F(263,1000)-F(75,1000)*v+F(159,100)*s)
    points=[(500,156,132),(567,74,163),(643,0,167),(757,0,0)]
    cost=0
    for p,q in zip(points,points[1:]):
        mid=[F(x+y,2) for x,y in zip(p,q)]
        cost+=F(q[0]-p[0],6000)*(section(p)+4*section(mid)+section(q))
    return -(-cost*BASE*UNIT//(16*RATE))

def supplements(which):
    # Values at knots. All arguments X, Y, A, den in units of 1e-9.
    b,m,p=CUTS[which]
    hh=(2000-b)*N-m*grid-p*states*D
    shift=np.zeros_like(hh,dtype=np.int64)
    def G(x,a):
        return ((600*a+264*x)*BASE+55*x*x)*x*x//(1200*10**24)
    end=240000
    for n,k in zip(*np.nonzero((hh>2400)&(hh<end))):
        h=int(hh[n,k])
        x=380970000-1097*h-80000*int(k)
        y=x-216000000+800*h
        a=284000000+35*h
        den=784000000-697*h
        assert 0<y<x<330000000 and den>595000000
        diff=G(x,a)-G(y,a)-1
        assert diff>0
        shift[n,k]=diff*(h-20)*UNIT//(8*RATE*den)
    return shift

def verify_profile(X):
    # Lower comparison for the input slice of the extra strip.
    j=np.arange(-27,1,dtype=np.int64)[:,None]
    s=np.arange(331,dtype=np.int64)[None,:]
    assert np.all(X[J-27:J+1,:331]>=284000000-700000*j+1320000*s+550*s*s)

def check():
    weights,count,add=extra_cells()
    loss=charge()
    assert N*N==UNIT and J*D==N and 4*BASE*12*UNIT*D<2**63
    # Before each step all grid values are at most 4*BASE. Interpolation uses
    # weights adding to D. Prefix and fractional-cell products, as well as
    # the products in the final division, fit signed 64-bit arithmetic.
    assert 16*BASE*UNIT < 2**63
    plans = [cut(i) for i in range(3)]
    G,W=geometry()
    X=Z=np.full((2*J+1,3*N+2),BASE,dtype=np.int64)
    R=BASE
    a0=supplements(0)
    # Omit the inner extra strip on the low slices near active bands.
    credit=np.zeros_like(X)
    credit[:,:N+1]=(a0*UNIT+RATE-1)//RATE
    primitive_credit=primitive(credit)
    def removal(which):
        b,m,p=CUTS[which]
        hh=(2000-b)*N-m*grid-p*states*D
        total=primitive_credit(grid,np.full_like(grid,UNIT))
        lower=primitive_credit(grid,(UNIT-hh).clip(0,UNIT))
        # Charge enough even with the two rounded primitives.
        return 2*np.where((hh>=-2400)&(hh<=244800),total-lower+2,0)
    d0=removal(0)
    for step in range(STEPS+1):
        M = R*UNIT//RATE
        assert 0<M<=4*BASE and 0<X.min()<=X.max()<=4*BASE
        assert 0<Z.min()<=Z.max()<=4*BASE
        F = primitive(X)
        l=ordinary(F,M,plans[0])
        z=ordinary(F,M,plans[1])
        r=mass(primitive(Z),M,plans[2],G,W)
        gain=extra_mass(X,weights)
        r+=gain-loss
        l[:,:N+1]+=4*a0-d0
        if step==STEPS:
            break
        X,Z,R=(l-1600)*UNIT//(4*RATE),(z-1600)*UNIT//(4*RATE),(r-320)*UNIT//RATE
    gaps=[int(np.min((a*UNIT-b*(4*RATE))//(4*UNIT))) for a,b in [(l,X),(z,Z)]]
    verify_profile(X)
    assert loss==charge(X)
    core=stats(X-credit,M)
    gaps.append((r*UNIT-R*RATE)//UNIT)
    assert max(M,R)<=2*BASE
    assert min(gaps[:2])>=420 and gaps[2]>=320, gaps
    return dict(strip_sum=int(a0.sum()),core=core,removal=int(d0.sum()),extension_cells=add,extension_cost=loss,extra_cell_count=count,extra_margin_term=gain,X=stats(X,M),Z=stats(Z,M),R=R,M=M,rate=RATE,steps=STEPS,
                node_margins=gaps,shape=list(X.shape),status='PASS')

if __name__=='__main__':
    print(json.dumps(check(),indent=2,sort_keys=True))
