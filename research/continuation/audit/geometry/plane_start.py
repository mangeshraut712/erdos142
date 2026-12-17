"""Low memory exact scanner with CE extra weights cached, no certification."""
import sys,inspect
import high_input_cert as H
from plane_credit import *
from high_input_cert import old, KNOTS, F, evaluate, gate_charge, math
G,E=series()
a,b=old.grid,old.states
weights=np.load('replay/clip_weights.npz')['Wg']
H0=1500000-1500*a+1000*b
w=np.arange(-1000,1001,dtype=np.int64)
rawx=500000+1500*w-1000*b
rawz=564000+1414*w
nx=full(rawx)+continuation(rawx,G)-fee(rawx)
nz=full(rawz)+continuation(rawz,G)-fee(rawz)
old.CUTS[0]=(500,1500,-100)
old.NODES=KNOTS
cuts=[old.cut(i) for i in range(3)]
G0,W=old.geometry()
U=10**6
def scan(rate,tailbase=1256000000):
    old.RATE=H.RATE=rate
    H.LAM=F(rate,U)
    H.MU=H.LAM+F(1,S)
    old_right=evaluate(rate)[0]
    right=math.ceil(old_right*F(203,200))
    high=math.ceil(F(gate_charge()['cost'])*560684/rate*F(41,40))
    print('rate, charges',rate,old_right,right,high)
    p1=[H.strip(1436000-1414*w,w) for w in range(880,1001)]
    chord=sum((i+493)*(q+r-80) for i,(q,r) in enumerate(zip(p1,p1[1:]),880))
    hat=chord*S//(32000*1169*(1000*rate+1))
    deep=H.fourth()['fourth_floor']
    print('hat, deep',hat,deep)
    X=Z=np.full((201,3002),1003000000,dtype=np.int64)
    R=1003000000
    length=np.maximum(0,176000-2*H0)-np.maximum(0,-H0)
    extra=np.where(2*H0<176000,212*((176000-H0)**2-np.maximum(0,H0)**2),0)
    for step in range(41):
        M=R*U//rate
        I=old.primitive(X)
        x=old.ordinary(I,M,cuts[0])
        z=old.ordinary(I,M,cuts[1])
        m=(length*(M-tailbase)+extra+U-1)//U
        x[:,:1001]-=m
        x[:,1001:]+=nx
        z[:,1001:]+=nz
        gain=old.extra_mass(X,weights)
        r=old.mass(old.primitive(Z),M,cuts[2],G0,W)+gain-right-high+H.HAT+H.DEEP
        if step<40:X,Z,R=(x-1800)*U//(4*rate),(z-1800)*U//(4*rate),(r-320)*U//rate
    margins=[int((x*U-4*rate*X).min()//(4*U)),int((z*U-4*rate*Z).min()//(4*U)),(r*U-rate*R)//U]
    print('margins, r, M, R',margins,r,M,R)
    print('profile',H.check_profile(X,M),H.check_profile(Z,M))
    Qmax=int(Z[:,:677].max())
    Qcap=old.mass(old.primitive(Z),M,cuts[2],G0,W)-H.restricted_mass(old.primitive(Z),M,cuts[2],G0)
    print('Z at .676 maximum, Qcap',Qmax,Qcap)
    print('gain',gain)
    print('tail',int((X[187:,720:1001]-tailbase-424000*(np.arange(720,1001)-1000)).min()))
    print('neg',int((X[90:101,456:601]-1005000000-950000*(np.arange(456,601)-500)).min()))
    np.savez(f'replay/planes_{rate}.npz',X=X,Z=Z,R=R,M=M)
    try:print('fixed',check_fixed(X))
    except:print('fixed failed')
    try:print('rectangle',H.rectangle_checks(X,M))
    except:print('rectangle failed')
if __name__=='__main__':scan(*map(int,sys.argv[1:]))
