"""Explore a symmetric half-integer ordinary cut for the asymmetric lift."""
from pathlib import Path
import sys,math
from fractions import Fraction as F
from third_cert import old,np,KNOTS,volume,evaluate
from gate_audit import NEW,charge
U,S=10**6,10**9
old.CUTS[0]=(500,1500,-100)
old.NODES=KNOTS
def supplement(h,w,rate):
    x=391970000-1100*h-100000*w
    y=x-216000000+800*h
    assert 0<y<x<330000000
    def G(x):
        a=284000000+35*h
        return ((600*a+264*x)*S+55*x*x)*x*x//(1200*10**24)
    return (G(x)-G(y)-1)*(h-20)*U//(8*rate*(784000000-700*h))
def bonus(y,raw):
    Z=np.maximum(0,100000+500*y-100*np.arange(2001,dtype=np.int64))
    A=1010000-475*y
    R=np.minimum(Z,np.maximum(0,Z+3*raw//2))
    def F0(w):return w*w*(60*A+19*w)
    return (F0(Z)-F0(R))//201960000000
def calibration(rate,y,init):
    old.RATE=rate
    a,b=old.grid,old.states
    h=1500000-1500*a+1000*b
    g=2000*y
    w=np.arange(-1000,1001,dtype=np.int64)
    nx=bonus(y,500000+1500*w-1000*b)
    nz=bonus(y,564000+1414*w)
    pos=np.zeros_like(h)
    for j,i in zip(*np.where((h>g+2500)&(h<239900))):
        pos[j,i]=supplement(int(h[j,i]),int(i),rate)
    core=np.zeros((201,3002),dtype=np.int64)
    core[:,:1001]=(pos*U+rate-1)//rate
    I=old.primitive(core)
    d=2*np.where((h>=g-2500)&(h<=244900),I(a,np.full_like(a,U))-I(a,np.clip(U-h,0,U))+2,0)
    T=core[188:,:1001]
    cap=int(np.max(T[:,:-1].sum(axis=1)+T[:,1:].sum(axis=1)))
    cap=(cap+3999)//4000
    p1=[supplement(1436000-1414*w,w,rate) for w in range(880,1001)]
    num=sum((i+493)*(q+r-2*cap-80) for i,(q,r) in enumerate(zip(p1,p1[1:]),880))
    hat=num*S//(32000*1169*(1000*rate+1))
    print('core',cap,'hat',hat,'pos',int(pos.sum()),'charge',int(d.sum()),'bonus',int(nx.sum()),int(nz.sum()),flush=True)
    X=Z=np.full_like(core,S)
    R=S
    old.KNOTS=NEW
    cuts=[old.cut(i) for i in range(3)]
    G,W=old.geometry()
    low=(evaluate(rate)[0]*203+199)//200
    high=math.ceil(F(charge()['cost'])*560684/rate*F(41,40))
    L=np.maximum(0,g-2*h)-np.maximum(0,-h)
    q=np.where(2*h<g,175*((g-h)**2-np.maximum(0,h)**2),0)
    for step in range(41):
        M=R*U//rate
        I=old.primitive(X)
        x=old.ordinary(I,M,cuts[0])
        z=old.ordinary(I,M,cuts[1])
        fee=(L*(M-1256000000)+q+U-1)//U
        x[:,:1001]+=4*pos-d-fee
        x[:,1001:]+=nx
        z[:,1001:]+=nz
        gain=old.extra_mass(X,init)
        r=old.mass(old.primitive(Z),M,cuts[2],G,W)+gain-low-high+2350+5750
        if step<40:X,Z,R=(x-1800)*U//(4*rate),(z-1800)*U//(4*rate),(r-320)*U//rate
    print('rate',rate,'y',y,'M',M,'R',R,'gain',gain,'low',low,'high',high,
          'margins',int((x*U-4*rate*X).min()//(4*U)),int((z*U-4*rate*Z).min()//(4*U)),(r*U-rate*R)//U,flush=True)
    tail=(X[190:201,800:1001]-350000*(np.arange(800,1001)-1000)).min()
    rect=(X[90:101,470:601]-950000*(np.arange(470,601)-500)).min()
    t=np.arange(40,61,dtype=np.int64)[:,None]*10
    b=np.arange(120,451,dtype=np.int64)[None,:]
    B=278692*10**6+(1404124*b-75628*t)*1000+396183*b*b-50737*t*b+1743*t*t
    poly=(203*B//200-1000*X[140:161,120:451]).min()
    cap=(41*(290000000-700000*np.arange(9,38)[:,None]+1560000*np.arange(86))//40-X[109:138,:86]).min()
    print('tail',tail,'rect',rect,'poly',poly,'cap',cap,flush=True)
    np.savez('replay/tune_%d_%d.npz'%(rate,y),X=X,Z=Z,R=R)
if __name__=='__main__':
    init=np.load('replay/clip_weights.npz')['Wg']
    for y in map(int,sys.argv[2:]):calibration(int(sys.argv[1]),y,init)
