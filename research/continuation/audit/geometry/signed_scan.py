"""Fast proxy for the signed lower lift."""
import sys,math
import high_input_cert as H
from plane_credit import *
from high_input_cert import old,KNOTS
old.CUTS[0]=(500,1500,-100)
old.NODES=KNOTS
a,b=old.grid,old.states
U=10**6
weights=np.load('replay/clip_weights.npz')['Wg']
h=1500000-1500*a+1000*b
w=np.arange(-1000,1001,dtype=np.int64)
rawx=500000+1500*w-1000*b
rawz=564000+1414*w
cuts=[old.cut(i) for i in range(3)]
G,W=old.geometry()
length=np.maximum(0,176000-2*h)-np.maximum(0,-h)
extra=np.where(2*h<176000,212*((176000-h)**2-np.maximum(0,h)**2),0)
seq,E=series()

def nxz(lam):
    nx=full(rawx)+continuation(rawx,seq)-fee(rawx)
    nz=full(rawz)+continuation(rawz,seq)-fee(rawz)
    x0=500000+1500*a-1000*b-U
    v=np.pad(x0,[(0,0),(1000,0)])
    supp=(full(v)+continuation(v,seq))[:,1000:]
    signed=supp*2000//int(lam)
    discount=200000*(abs(x0)<=2500)
    return nx,nz,signed-discount

def scan(rate,start=1003000000,L=565,steps=40,right=114000,high=17000):
    old.RATE=H.RATE=rate
    X=Z=np.full((201,3002),start,dtype=np.int64)
    R=start
    nx,nz,supp=nxz(L)
    print('signed',supp.sum(),supp.max(),'n',nx.sum(),nz.sum())
    for step in range(steps+1):
        M=R*U//rate
        I=old.primitive(X)
        x=old.ordinary(I,M,cuts[0])
        z=old.ordinary(I,M,cuts[1])
        m=(length*(M-1240000000)+extra+U-1)//U
        x[:,:1001]+=supp-m
        x[:,1001:]+=nx
        z[:,1001:]+=nz
        gain=old.extra_mass(X,weights)
        r=old.mass(old.primitive(Z),M,cuts[2],G,W)+gain-right-high+H.HAT
        if step<steps:X,Z,R=(x-2400)*U//(4*rate),(z-2400)*U//(4*rate),(r-350)*U//rate
    margins=[int((x*U-4*rate*X).min()//(4*U)),int((z*U-4*rate*Z).min()//(4*U)),(r*U-rate*R)//U]
    print('margins, r, M, R',margins,r,M,R)
    Qmax=int(Z[:,:677].max())
    Qcap=old.mass(old.primitive(Z),M,cuts[2],G,W)-H.restricted_mass(old.primitive(Z),M,cuts[2],G)
    print('Z at .676 maximum, Qcap',Qmax,Qcap,'gain',gain)
    print('tail',int((X[187:,720:1001]-1240000000-424000*(np.arange(720,1001)-1000)).min()))
    print('neg',int((X[90:101,456:601]-1005000000-950000*(np.arange(456,601)-500)).min()))
    np.savez(f'replay/signed_{rate}.npz',X=X,Z=Z,R=R,M=M)
    for A in X,Z:
        print('profile',A.min(),A.max(), 1000*max(abs(np.diff(A[:,i:j])).max() for i,j in [(0,1001),(1001,3002)]), 100*abs(np.diff(A,axis=0)).max(),
               (A[:,1001]-A[:,1000]).min(),(A[:,0]+A[:,1000]-M).min())
    try:print('fixed',check_fixed(X))
    except Exception as e:print('fixed fail',e)
if __name__=='__main__':scan(*map(int,sys.argv[1:]))
