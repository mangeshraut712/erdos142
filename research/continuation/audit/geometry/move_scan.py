"""Uncertified parameter search for the signed construction.
Continuous surrogate using fixed profiles and coarse knots. None of the
floating-point rates here are transferred to integers.
"""
import os,sys,time
import numpy as np
from scipy.optimize import minimize
G_KNOTS=np.array(((500,159),(505,151),(520,130),(535,111),(540,105),(555,88),(565,77),(580,61),(600,41),(620,22),(640,4),(645,0),(1000,0)),float)/1000
V=lambda x:.564+1.414*x
U=lambda x:.676+1.169*x
pos=lambda x:np.maximum(x,0)
lo=lambda x:np.minimum(x,1)
def cum(x,dx):
    return np.concatenate([np.zeros_like(x[...,:1]),np.cumsum((x[...,:-1]+x[...,1:])*(dx/2),axis=-1)],axis=-1)
def trap(x,dx):
    return ((x[...,:-1]+x[...,1:])*(dx/2)).sum(axis=-1)

def fast(X,t):
    n=X.shape[1]-1
    z=lo(pos(t))*n
    i=np.minimum(n-1,z.astype(int))
    d=z-i
    k=np.arange(n+1)
    return (1-d)*X[k,i]+d*X[k,i+1]
def interp_shape(X,n,j):
    z=np.arange(n+1)*j/n
    k=np.minimum(z.astype(int),j-1)
    d=(z-k)[:,None]
    return X[j+k,:n+1]*(1-d)+X[j+1+k,:n+1]*d

def indexed(t,r,n,j,hi=1):
    v=r*j+j
    i=np.clip(v.astype(int),0,2*j-1)
    t=np.broadcast_to(np.clip(t,0,hi)*n,np.broadcast_shapes(t.shape,r.shape))
    idx=np.minimum(t.astype(int),hi*n-1)
    f=t-idx
    e=v-i
    def integral(S):
        return ((1-f)*S[i,idx]+f*S[i,idx+1])*(1-e)+((1-f)*S[i+1,idx]+f*S[i+1,idx+1])*e
    return integral

def cost_integral(t,S,D):
    # S=(b,p,m,C,d).
    b,p,m,C,d=S
    k=m*m-p
    c=b+2*p+m*d-m*m*C
    h=m-1.169
    u=k*t+c+.324+h*.5
    v=k*t+c-.676+h
    y=np.minimum(C,t)
    def area(a,n):
        x=pos(a-k*(t-y))
        return x**n+n*k*pos(t-C)*x**(n-1)
    return (.0015*(pos(y-1)**2/2+pos(y-1)*pos(t-C))+
       .06*(area(u,3)-area(u-.204,3))/(6*k*k)+.192*.331/h*area(v,4)/(12*k*k))
class Variation:
 def __init__(self,n=100,j=20):
    self.n,self.j=n,j
    self.t=np.arange(n+1)/n
    self.v=np.arange(-j,j+1)[:,None]/j
    self.w=np.arange(-n,n+1)/n
    a=self.t
    half=a[:n//2+1]
    self.win=np.min([(y-half+2*half*z)/(y+half) for y,z in G_KNOTS[:-1]],axis=0)
    self.g=np.interp(a,*G_KNOTS.T)
    # Restrict the saved weights to our basis by bilinear interpolation.
    q=np.load('replay/clip_weights.npz')['Wg']/(64*4000*1e12)
    r,z=np.indices(q.shape)
    vr=j+r*j/100; vt=z*n/1000
    i=np.minimum(vr.astype(int),2*j-1); k=np.minimum(vt.astype(int),n-1)
    d,e=vr-i,vt-k
    P=np.zeros((2*j+1,n+1))
    for x in (0,1):
        for y in (0,1):
            np.add.at(P,(i+x,k+y),q*(d if x else 1-d)*(e if y else 1-e))
    self.grid=P
    self.vgrid=np.arange(0,309)/1000
    self.terminal_bonus_v=np.minimum(.5,(.493+self.vgrid)/1.169)
    self.terminal_bonus_a=np.minimum(.5,(.324+self.vgrid)/1.169)
    self.Bz=V(self.w)
    self.lowz1=indexed(lo(V(a)),a,n,j)
    self.lowz0=indexed(pos(V(a)-1),a,n,j)
    self.highz=indexed(pos(V(self.w)),self.w,n,j,3)
    self.hitop=indexed(np.full(self.w.shape,3),self.w,n,j,3)
    self.calls=0
    self.best=(0,)
 def floor(self,Z,M):
    a,w,n=self.t,self.w,self.n
    p=n//2+1
    L=cum(Z[:n+1],1/n)
    H=cum(Z[n+1:],1/n)
    g=np.interp
    low0=g(lo(U(a)),a,L)-g(pos(U(a)-1),a,L)+M*pos(U(a)-1)
    low1=g(lo(U(a)),a,L)-g(pos(U(a)-1)+self.g,a,L)+M*pos(U(a)-1)
    high=L[-1]+H[-1]-g(pos(U(w)),a,L)-g(pos(U(w)-1),a,H[:n+1])
    Q=g(lo(U(a[:p])-1+self.win),a,L)-g(pos(U(a[:p])-1),a,L)
    return (2*trap(low0[:p],1/n)+2*trap(low1[p-1:],1/n)+trap(high,1/n)+trap(Q,1/n))/16
 def prepare(self,S):
    b,p,m,C,d=S
    F=(C-1)/2
    win=lambda r,x:b+m*x-p*r
    a,w,v,n,j=self.t,self.w,self.v,self.n,self.j
    low=win(v,a)
    high=win(v,w)
    ordinary=low<=C
    # Lower free and lower nonfree contributions on both lifts.
    L0=np.where(ordinary,pos(low-1),2*C-1-low)
    L1=np.where(ordinary,pos(low-1),low-1)
    T=lo(low)
    free=np.where(ordinary,2*pos(low-1),2*(C-1)-pos(low-2))
    P=indexed(T,a,n,j)
    B0=indexed(lo(L0),a,n,j)
    B1=indexed(lo(L1),a,n,j)
    H=indexed(high,w,n,j,3)
    fee=lambda r,t:(cost_integral(win(r,1),S,None)-cost_integral(win(r,lo(t)),S,None))/m
    fixed_H=fee(w,high)
    fixed_Z=fee(w,self.Bz)
    u=win(a[:,None],a)
    phi_top=(.564+b-p+1.414-m)/2+m*a
    s_top=(b-p+2*m-m*C+d)/2
    y=F*a
    lo_sigma=np.maximum(d/2,b-1+(m-p/m)*y+p*(b+p)/m)
    hi_sigma=lo(s_top+m*y)
    uy=win(y[:,None],a)
    def J(X,M,rate):
        Xx=interp_shape(X,n,j)
        def inner(X,u,c):
            A=cum(X,1/n)
            t=np.minimum(u,c)
            val=fast(A,t)-fast(A,u-1)+M*pos(t-1)
            return pos(val)/(2*rate)
        E=inner(Xx,u,np.minimum(C,phi_top))
        T=inner(E,uy,C)
        T=cum(T,1/n)
        G=pos(fast(T,hi_sigma)-fast(T,lo_sigma))/(2*rate)
        J1=cum(G,F/n)
        J2=cum(J1,F/n)
        over=b+p-F
        t=F+over*a
        right=np.interp(t,a,X[j,:n+1])
        P1=cum(right,over/n)
        P2=cum(P1,over/n)
        def L(z):
            return (np.interp(z,y,J2)+pos(z-F)*J1[-1]+np.interp(z,t,P2))/(2*m*rate)
        def N(r,u):
            base=b-p*r
            return L(base)-L(np.minimum(base,base+m*u))
        ln=2*N(a,low-1)
        hn=N(w,high)-fixed_H
        zn=N(w,self.Bz)-fixed_Z
        v0=self.vgrid
        hat=trap(self.terminal_bonus_v*N(v0,V(v0)-1),.001)/(32*rate)
        yy=(N(v0,np.maximum(-.218,V(v0)-1+.000002))-N(v0,-.000002))
        extra=7*trap(self.terminal_bonus_a*yy,.001)/(64*rate)
        return ln,hn,zn,hat+extra
    def step(X,Z,R,M,rate,charge=None):
        if charge is None:charge=J(X,M,rate)
        ln,hn,zn,terminal=charge
        L=cum(X[:,:n+1],1/n)
        U=cum(X[:,n+1:],1/n)
        T=np.concatenate([L,L[:,n:n+1]+U[:,1:]],axis=1)
        xlow=(2*P(L)-B0(L)-B1(L)+free*M+ln)/4
        top=self.hitop(T)
        xhigh=(top-H(T)+hn)/4
        zlow=(self.lowz1(L)-self.lowz0(L)+M*pos(V(a)-1))/2
        zhigh=(top-self.highz(T)+zn)/4
        r=self.floor(Z,M)+terminal+(self.grid*X[:,:n+1]).sum()/rate-.000128
        return np.concatenate((xlow,xhigh),axis=1),np.r_[zlow,zhigh],r,R,charge
    return step
 def rate(self,S,steps=18,full=False):
    self.calls+=1
    step=self.prepare(S)
    X=np.full((2*self.j+1,3*self.n+2),1.)
    Z=X[0]
    R=.802
    M=1.43
    rate=.562
    C=None
    for i in range(steps):
        x,z,r,m,C=step(X,Z,R,M,rate,None if i in [0,3,6,9,12,15] else C)
        r0=x.sum()/X.sum()
        # Normalize to R=.802 every round.
        norm=.802/r
        rate=r/R
        X,Z,R,M=x*norm,z*norm,r*norm,m*norm
    if rate>self.best[0]:self.best=(rate,tuple(S))
    if full:return X,Z,R,M,C,rate,r0
    return rate
if __name__=='__main__':
 n,j=map(int,sys.argv[1:3])
 s=Variation(n,j)
 x=np.array([.5,.1,1.5,1.912,.3])
 t=time.monotonic()
 def show(x):
    *_,rate,r0=s.rate(x,full=True)
    print(f'{s.calls:5d} {time.monotonic()-t:.3f} {rate:.9f} {r0:.9f} ',np.round(x,6),flush=True)
 show(x)
 for i in range(5):
    for d in [-.02,.02]:
        if i==2 and d<0:continue
        y=x.copy();y[i]+=d;show(y)
 if len(sys.argv)>3:
    bounds=[(.44,.62),(.035,.18),(1.5,1.62),(1.83,1.98),(.01,.46)]
    def obj(x):
        b,p,m,C,d=x
        penalty=pos(d-(b+p-2*m+m*C))**2+pos(.4-(b+p))**2
        rate=s.rate(x)
        if s.calls%20==0:print(s.calls,s.best,flush=True)
        return -rate+penalty
    result=minimize(obj,x,method='Nelder-Mead',bounds=bounds,options={'xatol':.0002,'fatol':.0000002,'maxiter':200})
    print(result)
