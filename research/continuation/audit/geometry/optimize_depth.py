"""Select potentially useful depth-dependent affine cuts. Exploratory only."""
import numpy as np
from scipy.optimize import minimize
from analyze_regions import X,R,Q,P
from new_profile import KNOTS
W=np.load('replay/outer.npz')['w']
lam=.560678
M=R/lam
def primitive(X,n=300,J=50):
    lo=np.c_[X[:,:n],X[:,n+1:-1]]
    hi=np.c_[X[:,1:n+1],X[:,n+2:]]
    pref=np.c_[np.zeros(len(X)),(lo+hi).cumsum(axis=1)/(2*n)]
    def value(r,t):
        x=J*(1+r)
        j=np.minimum(2*J-1,x.astype(int))
        a=x-j
        y=np.clip(n*t,0,3*n)
        k=np.minimum(3*n-1,y.astype(int))
        b=y-k
        def at(j):
            return pref[j,k]+b*((2-b)*lo[j,k]+b*hi[j,k])/(2*n)
        return at(j)*(1-a)+at(j+1)*a
    return value
def outer(f):
    grid=np.arange(0,1.0001,.001)
    high=np.arange(-1,1.0001,.001)
    low=grid[500:]
    left=grid[:501]
    def main(t,cut):
        U=.676+1.169*t
        a=np.maximum(U-1,0);b=np.minimum(U,1)
        return f(t,b)-f(t,a+cut)+M*a
    g=np.interp(low,*np.array(KNOTS).T/1000)
    n=high*0+3
    add=np.minimum.reduce([(y/1000-left+2*left*z/1000)/(y/1000+left) for y,z in KNOTS])
    U=.676+1.169*left
    u=np.maximum(0,U-1)
    v=np.minimum(1,U-1+add)
    def trap(x):return (x[0]/2+np.sum(x[1:-1])+x[-1]/2)*.001
    return (2*(trap(main(left,0))+trap(main(low,g)))+trap(f(high,n)-f(high,.676+1.169*high))+trap(f(left,v)-f(left,u)))/16
def score(n=240,J=40):
    v=np.arange(-J,J+1)[:,None]/J
    x=np.arange(n+1)/n
    y=np.arange(-n,n+1)/n
    t=np.arange(1001)*.001
    a=x*1.414+.564
    b=y*1.414+.564
    h=np.arange(51)*.01
    def extra(X):
        t0=np.arange(51)[:,None]*(J/100)+J
        j=np.minimum(t0.astype(int),2*J-1)
        c=t0-j
        t1=t*n
        k=np.minimum(t1.astype(int),n-1)
        u=t1-k
        def at(j):
            return X[j,k]*(1-u)+X[j,k+1]*u
        z=at(j)*(1-c)+at(j+1)*c
        return np.sum(W*z)/(4*100*10*64*(10**12)*lam)
    def zfun(S):
        def f(r,t):
            U=.564+1.414*r
            return np.where(t<1,
                (S(r,np.minimum(1,U))-S(r,np.maximum(0,U-1))+M*np.maximum(0,U-1))/(2*lam),
                (S(r,t*0+3)-S(r,U))/(4*lam))
        return f
    def transform(f,par):
        b,m,p=par
        u=b+m*x+p*v
        d=b+m*y+p*v
        g=np.clip(u-1,0,1)
        low=(f(x,np.minimum(1,u))-f(x,g)+M*g)/(2*lam)
        high=(f(y,y*0+3)-f(y,d))/(4*lam)
        return np.concatenate([low,high],axis=1)
    def objective(par):
        I=Q
        for row in par.reshape(-1,3)[::-1]:
            flat=transform(I,row)
            I=primitive(flat,n,J)
        low=(I(x,np.minimum(a,1))-I(x,np.maximum(a-1,0))+M*np.maximum(a-1,0))/(2*lam)
        high=(I(y,3+y*0)-I(y,b))/(4*lam)
        z=np.r_[low,high][None,:]
        F=outer(primitive(z,n,0))
        return F+extra(flat)
    return objective
III=np.array([.492,1.497,-.08])
def run(depth=1,n=200,J=32,in0=None):
    s=score(n,J)
    v=np.tile(III,depth)
    base=s(v)
    f=lambda p:(base-s(p))*1.e6
    p=minimize(f,v if in0 is None else in0,method='L-BFGS-B',bounds=[(.35,.7),(1.25,1.7),(-.2,.1)]*depth,options=dict(maxiter=24,ftol=1.e-9,eps=1.e-5))
    print('opt',n,J,depth,p.nit,p.message,'gain',-p.fun*1.e3,'par',p.x,flush=True)
    return p.x
if __name__=='__main__':
    for d in (1,2,3):
        p=run(d,n=120,J=25)
        p=run(d,n=240,J=50,in0=p)
