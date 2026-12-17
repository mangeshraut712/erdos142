"""Differential comparison for a cut used only on the high input."""
import numpy as np
from analyze_regions import X,Q,R,lam
def density(t,v):
    y=(100+100*t)
    j=np.minimum(199,y.astype(int))
    h=y-j
    k=np.minimum(2999,(v*1000).astype(int).clip(0))
    g=(1000*v-k).clip(0,1)
    l=k+(k>=1000)
    return (1-h)*((1-g)*X[j,l]+g*X[j,l+1])+h*((1-g)*X[j+1,l]+g*X[j+1,l+1])
def data(n=600):
    t=(np.arange(2*n)+.5)/n-1
    b=((np.arange(2*n)+.5)/n-1)[:,None]
    V=.564+1.414*t
    x=density(t,V)
    dx=np.where(V>0,x,0)
    l=np.where(V<1,dx,R/lam-density(t,np.maximum(0,V-1)))
    mask=(t>=0)&(t>=.676+1.169*b)
    # high companion inside H at 2+t iff t>=U(b)-2. For b>0.277, this
    # masks some t<0 where V(t)>0.
    hm=t>=.676+1.169*b-2
    f=1e9*(2*l*mask-dx*hm)/(64*lam*n*n)
    return b,t,f
if __name__=='__main__':
 b,t,f=data(800)
 for p in [.0,-.25,-.5,-.58,-.65,-.8]:
   z=f[b[:,0]<p]
   print('up to b',p,'total',z.sum(),'slope',np.sum(t*z))
   print(np.rint(z.sum(axis=0).reshape(20,-1).sum(axis=1)))
 print('variations')
 for A,B,C in [(1,0,0),(0,1,0),(0,0,1),(.5,1,0),(.5,0,1),(.324,1,-1.169)]:
    line=A+B*t+C*b
    print(A,B,C,'slope',np.sum(line*f),'hinge',np.sum(np.maximum(line,0)*f))
