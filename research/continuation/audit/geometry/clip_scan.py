"""Uncertified local search for retaining a wider negative window."""
from pathlib import Path
import types
import numpy as np
src=Path('move_scan.py').read_text().split("if __name__")[0]
src=src.replace('b,p,m,C,d=S','b,p,m,C,d,zfloor=S')
src=src.replace('lo_sigma=np.maximum(d/2','lo_sigma=np.maximum(zfloor')
src=src.replace('s_top=(b-p+2*m-m*C+d)/2','''phi_top=np.maximum(phi_top,(.564+b-((m-1.414)-p/m)-(2-b+p)*p/m)/2+(m-p/m)*a)
    s_top=(b-p+2*m-m*C+d)/2''')
src=src.replace('-.000128','-.000135502')
exec(src)
base=cost_integral

def losses(S,Z,n=400,dt=.004,full=False):
    b,p,m,C,d,z0=S
    r=np.arange(0,3*n)/n
    j=(len(Z)-2)//3
    z=np.where(r<1,np.interp(r,np.arange(j+1)/j,Z[:j+1]),np.interp(r-1,np.arange(2*j+1)/j,Z[j+1:]))
    zz=np.where(r<1,np.interp(r+1/n,np.arange(j+1)/j,Z[:j+1]),np.interp(r+1/n-1,np.arange(2*j+1)/j,Z[j+1:]))
    z=np.maximum(z,zz)
    t=1+dt*np.arange(1,int(np.ceil((C-1)/dt))+1)
    k=m*m-p
    A=b+2*p+m*d-p*C+k*(t-C)
    below=(r-A[:,None])/m
    D=pos(d-2*z0+m*(t-C))
    H=pos(lo((r+1/n-.676)/1.169)-np.maximum(-1,np.minimum(below,1-D[:,None])))
    Q0=np.minimum(.5,(r+1/n+.324)/1.169)
    Q0=np.minimum(Q0,(.676-r)/.513)
    Q=pos(Q0-pos(below))*(r<.676)
    cost=(.00112+((H+Q)@z)/(16*n)+D*1.430/8)/(4*.562**3)
    if full:return t,cost
    N=3*int(np.ceil(1/dt))
    y=np.arange(N+1)*dt
    B=(pos(y[:,None]-t+dt)**2-pos(y[:,None]-t)**2)@cost/2
    return lambda t,S,D:np.interp(t,y,B)

if __name__=='__main__':
 n,j=map(int,sys.argv[1:3])
 s=Variation(n,j)
 x=np.array([.51,.1,1.5,1.886,.32,.16])
 X,Z,R,M,c0,r,r0=s.rate(x,full=True)
 def obj(x,show=False):
    global cost_integral
    b,p,m,C,d,z=x
    penalty=pos(2*z-d)**2+pos(d-2*z-.35)**2+pos(.4-(b+p))**2
    cost_integral=losses(x,Z)
    *_,r,r0=s.rate(x,full=True)
    if show:
        t,c=losses(x,Z,full=True)
        print(f'{r:.9f} {r0:.9f} {c[-1]:.5f} {c.sum()*.004:.6f}',np.round(x,5),flush=True)
    return -r+penalty
 for d in [.28,.32,.36,.40,.44]:
    for e in [.0,.08,.16,.24,.32]:
        if e>d:continue
        y=x.copy();y[4]=d;y[5]=(d-e)/2;obj(y,True)
 if len(sys.argv)>3:
    bounds=[(.49,.56),(.035,.17),(1.5,1.56),(1.83,1.96),(.18,.65),(0,.20)]
    x=np.array([.51,.10,1.5,1.886,.40,.06])
    result=minimize(obj,x,method='Nelder-Mead',bounds=bounds,options={'xatol':.00015,'fatol':.0000002,'maxiter':260})
    print(result);obj(result.x,True)
