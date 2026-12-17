"""Estimate a separate high-input restriction on the lower low lift."""
from shear_scan import *
from third_cert import old,KNOTS
def schedule(delta,C=1.934,mode='all',minimum=0,delta_m=0):
    b0=1.7-.75*C-delta
    out=[]
    for i in grid[t+1/n<=(C-1)/2]:
        l=max(0,43*(i+1)/(30*n)-.46,-delta)
        h=b0+1.5*i/n
        r=np.arange(max(0,int(np.ceil(l*n))),min(n,int(np.floor(h*n))))
        L,R=W(i,r)
        q=r/n+delta
        qpart=q<.75 if mode!='none' or i/n<minimum else q<-10
        lost=np.where(qpart,-.04475+delta_m,.3725)+1.5*q+.05*(C-1)-.1*(i+1)/n
        caps=np.minimum(R,lost)
        vals=integ(H,r,L,caps)
        if mode=='all' or i/n<minimum:vals[qpart]=integ(Q,r[qpart],L[qpart],caps[qpart])
        out.append(vals.sum()/(2*U*n))
    return np.array(out)
def data():
    old.NODES=KNOTS
    d=np.load('replay/newneg_560783_66_200.npz')
    X,Z,R=d['X'],d['Z'],int(d['R'])
    M=R*10**6//560783
    I=old.primitive(Z)
    G0,W0=old.geometry()
    g=old.grid[:501]; u=676000+1169*g
    y=I(g,u-10**6+W0)-I(g,np.maximum(0,u-10**6))-1
    Qcost=old.integral(y)//32000
    return X,Z,R,Qcost
def evaluate(z,mode='all',minimum=0,delta_m=0,quiet=False):
    A=schedule(z,mode=mode,minimum=minimum,delta_m=delta_m)
    r=np.arange(-1000,1001)/1000
    raw=.564+1.414*r
    t=(np.arange(len(A))+.5)/n
    def J(y):
        return (np.maximum(0,y[:,None]-t)*A).sum(axis=1)/(3*U*n)
    y=.5-.1*r
    gain=J(y)-J(y+np.minimum(0,1.5*raw))
    if mode=='none':L=Qco+610000
    elif mode=='first':L=610000
    else:L=0
    ΔM=L/1e9/.56**2
    lo=1+2*minimum
    base=np.clip((np.maximum(0,raw)*1.5-.5-.1*r-2*minimum),0,2)
    top=np.maximum(0,1-.1*r-2*minimum)
    p=1.934-lo
    def f(x):return (x*x-np.maximum(0,x-p)**2)/3
    loss=np.maximum(0,f(top)-f(base))*ΔM/2.24
    rate=(gain-loss).sum()/1000
    if not quiet:print('%6s %.4f %.3f '%(mode,z,minimum),*(round(v,7) for v in (A.sum()/n,gain.sum()/1000,loss.sum()/1000,rate)))
    return rate
X,Z,R,Qco=data()
if __name__=='__main__':
    print('Qcost',Qco)
    for j in [0,.05,.1,.15,.2]:
        for mode in ['all','first','none']:
            evaluate(j,mode)
    for m in [0,.05,.1,.15,.2,.25,.3,.35]:
        for mode in ['first','none']:evaluate(.055,mode,m)
