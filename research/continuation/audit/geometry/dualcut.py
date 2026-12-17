import numpy as np
from analyze_regions import X,Q,R,lam
from branch_scan import density
from new_profile import KNOTS
M=R/lam

def dZ(n):
    b=((np.arange(2*n)+.5)/n-1)[:,None]
    t=(np.arange(3*n)+.5)/n
    U=.676+1.169*b
    dn=np.where(t>=U,1.,0.)
    wt=np.interp(b,*np.array(KNOTS).T/1000)
    low=(b>=0)&(t<1)&(t<U)&(t>=U-1+(b>=.5)*wt)
    W=np.minimum.reduce([(y/1000-b+2*b*z/1000)/(y/1000+b) for y,z in KNOTS])
    ex=(b>=0)&(b<.5)&(t<1)&(t<U-1+W)&(t>=U-1)
    return (dn+2*low+ex)*1.e9/(16*n*n)

def gbar(v,r,cut=0):
    if cut==0:return .492+1.497*r-.08*v
    if cut==1:return .564+1.414*r+0*v
    if cut==2:return .676+1.169*r+0*v

def adj(W,cut=0):
    n=W.shape[1]//3
    r=(np.arange(2*n)+.5)/n-1;v=r[:,None]
    g=gbar(v,r,cut)
    Y=np.zeros_like(W)
    def add(z,w):
      i=np.floor(z*n+.5).astype(int).clip(0,3*n-1)
      np.add.at(Y,(np.broadcast_to(np.arange(2*n),i.shape),i),w)
    add(g,W[:,n:])
    add((g-1).clip(0,1),np.c_[W[:,:n]*0,W[:,:n]]*2)
    add(g.clip(0,1),np.c_[W[:,:n]*0,W[:,:n]]*(-2))
    return np.cumsum(Y,axis=1)/(4*lam*n)

def deriv(W,cut=0):
    n=W.shape[1]//3
    r=(np.arange(2*n)+.5)/n-1;v=r[:,None]
    g=gbar(v,r,cut)
    x=density(r,g)
    dl=np.where(g<1,x,M-density(r,np.maximum(0,g-1)))
    dl=np.where(g>=2,0,dl)
    dh=np.where(g>0,x,0)
    wh=W[:,n:];wl=np.c_[W[:,:n]*0,W[:,:n]]
    return v,r,(2*wl*dl-wh*dh)/(4*lam)
def obj(W,cut=0):
    n=W.shape[1]//3
    r=(np.arange(2*n)+.5)/n-1;v=r[:,None]
    g=gbar(v,r,cut)
    wh=W[:,n:];wl=np.c_[W[:,:n]*0,W[:,:n]]
    def calc(g):
       lo=g.clip(1,2)-1
       return (2*wl*(Q(r,np.minimum(g,1))-Q(r,lo)+M*lo)-wh*Q(r,g))/(4*lam)
    c=calc(g)
    def f(diff):
       return (calc(g+diff)-c).sum()
    return f,v,r
def approx(n):
   w=dZ(n);x=adj(w,1);y=x.copy()
   for i in range(16):x=adj(x);y+=x
   return w,adj(w,1),y
def inspect(W,cut=0):
   v,r,f=deriv(W,cut)
   print('ders',np.array([f.sum(),(r*f).sum(),(v*f).sum()]).round())
   print('by r',f.sum(axis=0).reshape(20,-1).sum(axis=1).round())
   print('by v',f.sum(axis=1).reshape(20,-1).sum(axis=1).round())
   import scipy.optimize as so
   z,V,T=obj(W,cut)
   res=so.minimize(lambda u:-1.e-5*z(u[0]+u[1]*r+u[2]*v),np.r_[.001,.001,-.001],method='Nelder-Mead')
   print('opt aff',res.x,-res.fun*1.e5)
   g=res.x[0]+res.x[1]*r+res.x[2]*v
   a=[]
   for theta in np.arange(36)*np.pi/18:
    y=np.cos(theta);b=np.sin(theta)
    for c in np.arange(-1.3,1.31,.05):
       a.append(((f*np.maximum(y*v+b*r+c,0)).sum(),c,y,b))
   print('H-slope',np.array(sorted(a,reverse=True)[:3]))
   print('normalized',np.array(sorted(a,key=lambda u:u[0]-max(0,u[1])*f.sum(),reverse=True)[:3]))
if __name__=='__main__':
   W,X1,XT=approx(120)
   for z,c in [(W,1),(X1,0),(XT,0)]:inspect(z,c)
