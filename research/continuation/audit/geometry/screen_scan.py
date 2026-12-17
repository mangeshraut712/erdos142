"""Explore additional shear to make the high-input restriction cheaper."""
import numpy as np,sys
from third_cert import old,KNOTS
old.NODES=KNOTS
G,W=old.geometry()
U=10**6
Z=np.load('replay/alt_561043_1912_0_125.npz')['Z']
I=old.primitive(Z)
r=old.grid[:501];u=676000+1169*r
top=u-U+W; bottom=np.maximum(0,u-U)
Q=I(r,top)-I(r,bottom)-1
Qbase=old.integral(Q)/32000
def plane_cost(planes):
    j=np.rint(planes*U).astype(int)[:,None]
    lo=np.minimum(top,np.maximum(bottom,j+1500*r))
    A=np.maximum(0,I(r,top)-I(r,lo)-1)
    lost=Qbase-(2*A.sum(axis=1)-A[:,0]-A[:,-1])/32000
    Hcap=1.42e9*(np.maximum(0,planes-.345)**2-np.maximum(0,planes-1.007)**2)/(.662*16)
    return (lost+Hcap+610000)/(4*.561**3)

def contact(A=.5088,d=0.,c=1.912,km=.004):
    full=np.r_[np.arange(1,c-1e-8,km),c]
    def partial(x):
        x=np.atleast_1d(x)
        mass=plane_cost(A-2.15*(c-full[1:]))
        return mass@((np.maximum(0,x[None,:]-full[:-1,None])**2-np.maximum(0,x[None,:]-full[1:,None])**2)/3)
    n=800
    t=np.arange(n)/n
    g=t[t<(c-1)/2]
    v=1.5*g+1.7-.75*c+d
    v=np.minimum(.9999,v)
    l=np.maximum(d,1.433333*(g+1/n)-.46)
    s=t[None,:]
    a,b=np.maximum(0,1.5*s-.5-.1*g[:,None]),np.minimum(1.912,.5+1.5*s-.1*g[:,None])
    b=np.minimum(b,a*0+1.5*s+.5*(A+.3+.1*c)-1.5*d-.1*g[:,None])
    X=np.load('replay/alt_561043_1912_0_125.npz')['X']/1e9
    # uniform parameter proxy around .4 and average minorant for phi loss
    y=np.r_[X[140,:1001],np.full(1000,1.42)]
    y[0:1000]-=np.maximum(0,.061-.1*.4)*1.1
    f=np.r_[0,(y[:-1]+y[1:]).cumsum()/2000]
    P=lambda t: np.interp(t,np.arange(2001)/1000,f)
    raw= (P(b)-P(a))/(2*.562)
    losses=np.maximum(0,.061-.1*s)*1.4*np.maximum(0,np.minimum(1,b)-a)-.02*np.maximum(0,np.minimum(1,b)-a)
    raw-=losses/(4*.562*.562)
    G=(raw*((s>=l[:,None]) & (s+1/n<=v[:,None]))).sum(axis=1)/(2*.562*n)
    r=np.arange(-1000,1001)/1000
    base=.5-.1*r
    u=.564+1.414*r
    low=np.minimum(1,u)*1.5+base
    loss=(partial(1.5+base)-partial(low))/1e9
    delta=np.maximum(0,base[:,None]-g)-np.maximum(0,base[:,None]-g+1.5*np.minimum(u[:,None],0))
    gain=delta@G/(3*.562*n)
    z=np.maximum(0,base-(c-1)/2)
    zz=np.minimum(z,np.maximum(0,z+1.5*u))
    T=lambda v:v*v*(.9632+.95*v/3)/(4*1.5*.562)
    full=T(z)-T(zz)
    return [A,d,c,G.sum()/n,gain.sum()/1000,loss.sum()/1000,(gain-loss).sum()/1000,(gain-loss+full).sum()/1000]
if __name__=='__main__':
    np.set_printoptions(precision=7,suppress=True)
    for s in np.arange(-.03,.101,.01):
        print(np.array(contact(.5088+3*s,s)))
    for s in np.arange(.34,.55,.02):print(np.array(contact(s)))
