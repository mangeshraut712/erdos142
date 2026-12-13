"""Rational subsolution for a family of torus blocks. No floating point."""
import json
import sys
import numpy as np

if not __debug__:
    sys.exit("Keep assertions enabled.")

N, J, BASE = 1000, 100, 10**9
D = N//J
UNIT = 10**6
RATE = 560650
STEPS = 40
CUTS = [(492,1497,-80), (560,1411,-11), (678,1164,0)]
NODES = [(500,154), (558,81), (642,0)]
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


# In each row use g, constant, w coefficient, tau coefficient.
# All four are in units 1/10**6.
CLEAN=[
 [(0,307150,903015,-1725584),(403938,54471,356229,-306039),
   (500000,-25219,297046,-29318)],
 [(0,559996,-11000,-3146067),(500000,59996,-11000,-337079)]]
PASS=[
 [(0,377613,648298,-1506755),(154806,272654,468104,-987946),
  (415202,96106,165002,-141755),(500000,18368,139481,83400)]]

AUX=10000
def extra_cells():
    assert N==1000 and J==100 and AUX%N==0 and UNIT%AUX==0
    n=AUX
    u=UNIT//n
    # Each pass reads a strip of 40 time rows.
    stride=n//N
    height=n//J
    assert N%J==0 and n%N==0
    weights=np.zeros((J//2+1,N+1),dtype=np.int64)
    total=0
    for start in range(0,n//2,height):
        count=np.zeros((height,n+1),dtype=np.int64)
        t,r=np.ogrid[start:min(n//2,start+height),:n//2]
        good=(t*1000>=1164*(r+1)-322*n)&(1411*(t+1)<=478*n+160*r)
        top=560*N+(N*(1411*(t+1)-11*r)+n-1)//n
        lo=np.maximum(0,(top-UNIT+2+u-1)//u)
        best=np.zeros_like(top)
        for branch in CLEAN+PASS:
            assert branch[0][0]==0 and branch[-1][0]==UNIT//2
            def value(x):
                g,a,b,c=x
                return a+(b*(r+(b<0))+c*(t+(c<0)))//n-1
            for l,h in zip(branch,branch[1:]):
                A=value(l)
                B=value(h)
                D=2*(h[0]-l[0])
                assert D>0 and (A-B).max()<D
                # An edge z is covered if top−z+2≤2g and z≤L(g)−1
                # anywhere on this segment, all quantities in micro-units.
                drop=np.maximum(0,A-B)
                high=np.maximum(A,B)
                cut=(D*high-drop*(top+2-2*l[0]))//(D-drop)
                trial=np.minimum(high,cut)//u
                best=np.maximum(best,np.where(top+2-trial*u<=2*h[0],trial,0))
        hi=np.where(good,best,0)
        assert hi.max()<n and lo.max()<n
        j,i=np.where(hi>lo)
        np.add.at(count,(j,lo[j,i]),1)
        np.add.at(count,(j,hi[j,i]),-1)
        total+=int(np.maximum(0,hi-lo).sum())
        np.cumsum(count,axis=1,out=count)
        vals=count[:,:n].reshape(height,N,stride)
        # At the center of each microcell the two interpolation
        # numerators are odd. Accumulate the four products separately.
        assert np.all(count>=0) and count.max()<=n//2
        uu=2*np.arange(height,dtype=np.int64)+1
        v=2*np.arange(stride,dtype=np.int64)+1
        for i,ui in enumerate([2*height-uu,uu]):
            for j,vj in enumerate([2*stride-v,v]):
                weights[start//height+i,j:N+j]+=ui@(vals@vj)
    assert weights.min()>=0 and int(weights.sum())==total*4*stride*height
    return weights

def extra_mass(X,weights):
    # Unbounded integer dot product to avoid overflow.
    scale=4*(AUX//N)*(AUX//J)
    dot=sum(int(x)*int(y) for x,y in zip(X[J:J+J//2+1,:N+1].flat,weights.flat))
    return dot*UNIT//(64*AUX**3*RATE*scale)

THIRD=1000
def third_cells():
    n=THIRD
    assert UNIT%(1000*n)==0 and n%J==0 and N%n==0
    mass=np.zeros((n//8,n+1),dtype=np.int64)
    total=0
    for start in range(0,n//2,25):
        r,i,j=np.ogrid[start:min(start+25,n//2),:n//2,:n//8]
        outer=1000*i >= -322*n+1164*(r+1)
        inner=1000*j >= -440*n+1411*(i+1)-11*r
        # Lower bound on C and upper bound on the next V.
        C=(90250*n+569200*r+290650*i-4044000*(j+1))//n
        vplus=(492*n+1497*(j+1)-80*i)*(UNIT//(1000*n))
        twice=933400
        ok=outer & inner & (C>0)
        assert C[ok].max()<470000 and vplus.max()<700000
        # (twice-vplus+eta-2)*C >= (eta+1)*twice
        top=(C*(twice-vplus-2)-twice)//((twice-C)*(UNIT//n))
        high=(492*n+1497*j-80*(i+1)-1)//1000
        hi=np.where(ok,np.maximum(0,np.minimum(top,high)),0)
        assert hi.max() < n
        ir,it,js=np.where(hi>0)
        np.add.at(mass,(js,0),1)
        np.add.at(mass,(js,hi[ir,it,js]),-1)
        total+=int(hi.sum())
    weights=mass.cumsum(axis=1)[:,:n].copy()
    assert weights.min()>=0 and int(weights.sum())==total
    return weights

def third_mass(X,weights):
    n=THIRD
    assert n%J==0 and N%n==0
    si=N//n
    ids=np.arange(n//8+1,dtype=np.int64)*si
    j,h=J+ids//D,ids%D
    f=((D-h[:,None])*X[j,:N+1]+h[:,None]*X[j+1,:N+1])//D
    line=np.minimum(f[:,1:],f[:,:-1])
    lower=np.minimum(line[1:],line[:-1]).reshape(n//8,n,si).min(axis=2)
    assert int(weights.sum())*(4*BASE)<2**63
    return int((lower*weights).sum())*UNIT**2//(256*n**4*RATE**2)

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
    weights=extra_cells()
    third=third_cells()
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
    a1=supplements(1)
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
    d0,d1=removal(0),removal(1)
    for step in range(STEPS+1):
        M = R*UNIT//RATE
        assert 0<M<=4*BASE and 0<X.min()<=X.max()<=4*BASE
        assert 0<Z.min()<=Z.max()<=4*BASE
        F = primitive(X)
        l=ordinary(F,M,plans[0])
        z=ordinary(F,M,plans[1])
        r=mass(primitive(Z),M,plans[2],G,W)
        gain=extra_mass(X,weights)
        increment=third_mass(X,third)
        r+=gain+increment
        l[:,:N+1]+=4*a0-d0
        z[:,:N+1]+=4*a1-d1
        if step==STEPS:
            break
        X,Z,R=(l-1600)*UNIT//(4*RATE),(z-1600)*UNIT//(4*RATE),(r-320)*UNIT//RATE
    gaps=[int(np.min((a*UNIT-b*(4*RATE))//(4*UNIT))) for a,b in [(l,X),(z,Z)]]
    verify_profile(X)
    core=stats(X-credit,M)
    gaps.append((r*UNIT-R*RATE)//UNIT)
    assert max(M,R)<=2*BASE
    assert min(gaps[:2])>=420 and gaps[2]>=320, gaps
    return dict(strip_sums=[int(a0.sum()),int(a1.sum())],core=core,removal=[int(d0.sum()),int(d1.sum())],third_cell_count=int(third.sum()),third_term=increment,extra_cell_count=int(weights.sum())//(4*(AUX//N)*(AUX//J)),extra_margin_term=gain,X=stats(X,M),Z=stats(Z,M),R=R,M=M,rate=RATE,steps=STEPS,
                node_margins=gaps,shape=list(X.shape),status='PASS')

if __name__=='__main__':
    print(json.dumps(check(),indent=2,sort_keys=True))
