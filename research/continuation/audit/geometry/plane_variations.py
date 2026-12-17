"""Scan actual plane-cost profiles and lower sigma alternatives."""
import numpy as np
from high_input_cert import old,KNOTS
old.NODES=KNOTS
old.CUTS[0]=(500,1500,-100)
P=np.load('replay/planes_561390.npz')
X=P['X']/1e9
Z=P['Z']/1e9
M=P['M']/1e9
s=np.arange(2001)/1000
h=np.arange(-1000,1001)/1000
q=np.arange(501)/1000
G,W=old.geometry()
dQ=.676+1.169*q-1
baseQ=np.maximum(0,dQ)
topQ=np.minimum(1,dQ+W/1e6)
baseH=np.maximum(0,.676+1.169*h)
f=np.r_[0,(np.r_[Z[0,:1001],Z[0,1002:]][:-1]+np.r_[Z[0,:1001],Z[0,1002:]][1:]).cumsum()/2000]
fz=lambda y: np.interp(y,np.arange(3001)/1000,f)
def plane_cost(C,A,t,B=2.15):
    a=A-B*(C-t)
    qx=np.maximum(baseQ[:,None],a+1.5*q[:,None])
    hx=np.maximum(baseH[:,None],a+1.5*h[:,None])
    qloss=np.trapezoid(fz(np.minimum(topQ[:,None],qx))-fz(baseQ[:,None]),q,axis=0)
    hloss=np.trapezoid(fz(hx)-fz(baseH[:,None]),h,axis=0)
    return (qloss+hloss)/16+.00061
def quick(delta,C=1.912,ex=0.,n=500,eta=0.,cost0=None):
    # adjusted eta intercept eta, unchanged projected W clipping
    t=np.linspace(1,C,301)
    A=.5088+3*delta+2*eta+.1*(1.912-C)
    costs=plane_cost(C,A,t) if cost0 is None else cost0(t)
    e=np.maximum(0,(ex*2-1.5*(C-t)))
    # approximate extra costs clipping z both sides
    costs+=e*0.105
    z=.5-.1*h
    l=.564+1.414*h
    def hx(u):
        return np.trapezoid(np.maximum(0,u[:,None]-t[None,:])*costs,t,axis=1)
    H=(hx(z+1.5)-hx(z+1.5*np.minimum(l,1)))*2/3/(4*.561**3)
    sy=np.arange(n)/n
    yy=sy[sy<(C-1)/2]
    sig=sy[None,:]; tt=yy[:,None]
    low=np.maximum(0,1.5*sig-.5-.1*tt)
    hi=np.minimum(C,.5+1.5*sig-.1*tt+eta)
    def x0(y):
        ff=np.r_[0,(X[140,1:1001]+X[140,:1000]).cumsum()/2000]
        return np.interp(y,np.arange(1001)/1000,ff)+M*np.maximum(0,y-1)
    G0=(x0(hi)-x0(low))/(2*.562)
    G0-=np.maximum(0,.06-.1*sig)*1.42*np.maximum(0,np.minimum(1,hi)-low)/1.25
    active=(sig>=np.maximum(delta-ex,1.4333333*tt-.46))&(sig<=1.7-.75*C+1.5*tt+delta)
    part=(G0*active).sum(axis=1)/(n*2*.562)
    v=np.maximum(0,z[:,None]-yy)
    gv=(v-np.maximum(0,v+1.5*np.minimum(l[:,None],0)))@part/(3*.562*n)
    print('d=%.3f'%delta,'A=%.4f'%A,'ex=%.3f'%ex,'E=%.3f'%eta,'K=%.5f %.5f %.5f'%((gv.sum(),H.sum(),(gv-H).sum())))
if __name__=='__main__':
    for delta in np.arange(.1,.275,.025):
        for ex in [0,.05,.1]:
            quick(delta,ex=ex)
    for eta in [0,-.015,-.04,-.08]:
        quick(.15,eta=eta)
