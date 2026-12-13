"""Rational subsolution for a family of torus blocks. No floating point."""
import json
import sys
import numpy as np

if not __debug__:
    sys.exit("Keep assertions enabled.")

N, J, BASE = 1000, 100, 10**9
D = N//J
UNIT = 10**6
RATE = 560583
STEPS = 40
CUTS = [(491,1497,-80), (556,1422,-11), (672,1162,0)]
NODES = [(500,150), (560,75), (640,0)]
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
    assert dw <= 3*BASE and 4*dv <= BASE
    return [int(X.min()),int(X.max()),int(X.sum()),dw,dv]

def check():
    assert N*N==UNIT and J*D==N and 4*BASE*12*UNIT*D<2**63
    # Before each step all grid values are at most 4*BASE. Interpolation uses
    # weights adding to D. Prefix and fractional-cell products, as well as
    # the products in the final division, fit signed 64-bit arithmetic.
    assert 16*BASE*UNIT < 2**63
    plans = [cut(i) for i in range(3)]
    G,W=geometry()
    X=Z=np.full((2*J+1,3*N+2),BASE,dtype=np.int64)
    R=BASE
    for step in range(STEPS+1):
        M = R*UNIT//RATE
        assert 0<M<=4*BASE and 0<X.min()<=X.max()<=4*BASE
        assert 0<Z.min()<=Z.max()<=4*BASE
        F = primitive(X)
        l=ordinary(F,M,plans[0])
        z=ordinary(F,M,plans[1])
        r=mass(primitive(Z),M,plans[2],G,W)
        if step==STEPS:
            break
        X,Z,R=l*UNIT//(4*RATE),z*UNIT//(4*RATE),r*UNIT//RATE
    gaps=[int(np.min((a*UNIT-b*(4*RATE))//(4*UNIT))) for a,b in [(l,X),(z,Z)]]
    gaps.append((r*UNIT-R*RATE)//UNIT)
    assert max(M,R)<=2*BASE
    assert min(gaps)>=1000, gaps
    return dict(X=stats(X,M),Z=stats(Z,M),R=R,M=M,rate=RATE,steps=STEPS,
                node_margins=gaps,shape=list(X.shape),status='PASS')

if __name__=='__main__':
    print(json.dumps(check(),indent=2,sort_keys=True))
