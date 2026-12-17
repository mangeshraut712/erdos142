"""Exploratory terminal deletion by pointwise slicing."""
from move_scan import *
def loss(S,Z,n=1000,dt=.002,ceiling=True):
    b,p,m,C,d=S
    r=np.arange(0,3*n)/n
    j=(len(Z)-2)//3
    z=np.where(r<1,np.interp(r,np.arange(j+1)/j,Z[:j+1]),np.interp(r-1,np.arange(2*j+1)/j,Z[j+1:]))
    zz=np.where(r<1,np.interp(r+1/n,np.arange(j+1)/j,Z[:j+1]),np.interp(r+1/n-1,np.arange(2*j+1)/j,Z[j+1:]))
    z=np.maximum(z,zz)
    t=1+dt*np.arange(1,int(np.ceil((C-1)/dt))+1)
    k=m*m-p
    A=b+2*p+m*d-p*C+k*(t-C)
    below=(r-A[:,None])/m
    H=pos(lo((r+1/n-.676)/1.169)-np.maximum(-1,below))
    Q0=np.minimum(.5,(r+1/n+.324)/1.169)
    if ceiling:Q0=np.minimum(Q0,(.676-r)/.513)
    Q=pos(Q0-pos(below))*(r<.676)
    return t,(.00102+((H+Q)@z)/(16*n))/(4*.561**3)
def proxy(S,Z,n=300,dt=.005):
    b,p,m,C,d=S
    ts,fees=loss(S,Z,n,dt)
    n=3*int(np.ceil(1/dt))
    y=np.arange(n+1)*dt
    B=(pos(y[:,None]-ts+dt)**2-pos(y[:,None]-ts)**2)@fees/2
    return lambda t,S,D:np.interp(t,y,B)
if __name__=='__main__':
 import move_scan as a
 n,j=map(int,sys.argv[1:3])
 s=Variation(n,j)
 base=a.cost_integral
 for prm in [[.5,.1,1.5,1.912,.3],[.51,.1,1.5,1.888,.32],[.51,.104,1.5,1.888,.32]]:
    x=np.array(prm)
    a.cost_integral=base
    X,Z,R,M,C,r,*_=s.rate(x,full=True)
    t,f=loss(x,Z)
    a.cost_integral=proxy(x,Z,1000,.002)
    r1=s.rate(x)
    print('candidate',prm,'rates',r,r1,'delta',r1-r,'maximum',f.max(),'sum',f.sum()*.002)
    print('T comparison',base(np.array([1.5,1.9,2.1]),x,None),a.cost_integral(np.array([1.5,1.9,2.1]),x,None))
