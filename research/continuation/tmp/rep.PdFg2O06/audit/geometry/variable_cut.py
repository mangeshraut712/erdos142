from analyze_regions import Q,X,Z,R,lam
from branch_scan import density
import numpy as np
from new_profile import KNOTS
M=R/lam
def profile(n=500):
   t=(np.arange(2*n)+.5)/n-1
   b=((np.arange(2*n)+.5)/n-1)[:,None]
   v=.564+1.414*t
   x=density(t,v)
   dx=np.where(v>0,x,0)
   l=np.where(v<1,dx,M-density(t,np.maximum(0,v-1)))
   U=.676+1.169*b
   mask=(t>=0)&(t>=U)
   hm=t>=U-2
   high=(2*l*mask-dx*hm)
   wt=np.interp(b,*np.array(KNOTS).T/1000)
   low=(b>=0)&(t>=0)&(t<U)&(t>=U-1+(b>=.5)*wt)
   W=np.minimum.reduce([(y/1000-b+2*b*z/1000)/(y/1000+b) for y,z in KNOTS])
   ex=(b>=0)&(b<.5)&(t>=0)&(t<U-1+W)&(t>=U-1)
   low=2*l*(2.*low+ex)
   return b,t,(high+low)*1.e9/(64*lam*n*n),high*1.e9/(64*lam*n*n)
def obj(n=240):
   b=((np.arange(2*n)+.5)/n-1)[:,None]
   t=(np.arange(2*n)+.5)/n-1
   U=.676+1.169*b
   mask=(t>=0)&(t>=U)
   hm=t>=U-2
   wt=np.interp(b,*np.array(KNOTS).T/1000)
   low=(b>=0)&(t>=0)&(t<U)&(t>=U-1+(b>=.5)*wt)
   W=np.minimum.reduce([(y/1000-b+2*b*z/1000)/(y/1000+b) for y,z in KNOTS])
   ex=(b>=0)&(b<.5)&(t>=0)&(t<U-1+W)&(t>=U-1)
   L=2.*low+ex+mask
   f=1.e9/(64*lam*n*n)
   def obj0(v):
       low=(Q(t,np.minimum(1,v))-Q(t,np.clip(v-1,0,1))+M*np.clip(v-1,0,1))*L*2
       high=-Q(t,v)*hm
       return f*(low+high).sum()
   def score(u):
       g,h,p=u[:3]
       v=g+h*t+p*b
       if len(u)>3:
           v+=np.maximum(0,u[3]+u[4]*t+u[5]*b)
       return obj0(v)
   return score
if __name__=='__main__':
 b,t,f,h=profile(640)
 for x in [1,b,t]:
    print('derivatives',np.sum(x*f),np.sum(x*(f-h)),np.sum(x*h))
 a=[]
 for i in range(40):
    x=2*np.pi*i/40
    line=b*np.cos(x)+t*np.sin(x)
    for c in np.arange(-1.25,1.26,.05):
      a.append((np.sum(f*np.maximum(line+c,0)),c,np.cos(x),np.sin(x)))
 print(np.array(sorted(a,reverse=True)[:5]))
 import scipy.optimize as so
 u0=np.r_[.564,1.414,.0]
 for n in [160,280]:
    s=obj(n)
    z=s(u0)
    res=so.minimize(lambda u:(z-s(u))*1.e-5,u0+np.array([0.,0.,-.01]),method='Nelder-Mead',options={'maxiter':120})
    print('best',n,res.x,-res.fun*1.e5,flush=True)
    print('p only',[(p,s(u0+[0,0,p])-z) for p in [-.04,-.02,-.01,-.005,.005]])
