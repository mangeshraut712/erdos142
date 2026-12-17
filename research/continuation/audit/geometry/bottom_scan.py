# Exploration only.
import numpy as np
from pathlib import Path
T=np.load('replay/state.npz')
X=T['X']*1.e-9
R=float(T['R'])*1.e-9
rates=.560674
mass=(X[:,:-1].sum(axis=1)+X[:,1:].sum(axis=1)-X[:,1000]-X[:,1001])/8000
v=np.arange(-100,101)*.01
def val(t,s):
    x=100+100*t;j=x.astype(int);a=x-j
    y=1000*s;k=y.astype(int);b=y-k
    return (1-a)*((1-b)*X[j,k]+b*X[j,k+1])+a*((1-b)*X[j+1,k]+b*X[j+1,k+1])
def scan(t0,w,d,L):
    m=1.497
    D=.492-.08*w+m*t0-1
    a=D-(m-L)*d/2
    if D<=0 or 2*D+1+(m-L)*d/2>2 or a<=0:return None
    B=2*max(d,a/L)
    if B>t0:return None
    q=(np.arange(100)+.5)/100
    x=d/2+q*d/2
    t=t0-x
    lo=np.maximum(0,D-m*x)
    hi=np.maximum(lo,a-L*x)
    value=(hi-lo)*val(t,(hi+lo)/2)
    gain=np.mean(value)*d/2/4
    cost=B*(R-np.mean(np.interp(t0-q*B,v,mass)))
    return gain-cost,gain,cost,a,B,D,d,L
if __name__=='__main__':
    print('R',R,'mass',mass[::10],'delta',R-mass[::10])
    for m,b in [(1.497,.492),(1.414,.564)]:
        for t0 in np.arange(.4,.731,.025):
            w=(1+t0-b)/m
            if not w<1:continue
            allpts=[r for d in np.arange(.02,t0/2,.004) for L in np.arange(.05,1.495,.02) if (r:=scan(t0,w,d,L)) is not None]
            if allpts: print('t0',round(t0,3),'best',np.round(max(allpts),6),'largest',np.round(max(allpts,key=lambda r:r[1]),6))
