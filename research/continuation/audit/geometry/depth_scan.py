"""Scan the width of a deeper interval in the negative mixed case."""
from pathlib import Path
import sys,math
from fractions import Fraction as F
from third_cert import old,np,KNOTS,volume,evaluate
from gate_audit import NEW,charge
from tune_clip import supplement,bonus
U,S=10**6,10**9
old.CUTS[0]=(500,1500,-100)
old.NODES=KNOTS
def partial(raw, y, small, cutoff):
    c=2-y/1e3
    a=.75 if not small else .7
    b=.5+.5*(1.5*(3-c)-1.5-.1) # .2+.75(1-c)
    b=.2+.75*(1.0-c) # t_z=4+2τ-c, V_z=.4+1.5(2+2τ-c), b=1.7-.75c
    b=1.7-.75*c
    e=(c-1)/2
    left=max((a-b)/1.5,cutoff)
    assert left<e
    q=(U//2-100*np.arange(-1000,1001,dtype=np.int64))/U
    p=np.minimum(q,q+1.5*raw/U)
    def H(q):
        T=np.minimum(e,q)
        W=np.maximum(T-left,0)
        d=1.5*left+b-a
        C=(.4974 if not small else .0054) 
        if small:raise ValueError
        # integral H(t)=[C d0+.75 d0²]+[1.5C+2.25d0]t+[1.6875]t² against (q-left-t)
        co=(C*d+.75*d*d,1.5*C+2.25*d,1.6875)
        A=(sum(g*W**(j+1)/(j+1) for j,g in enumerate(co)))
        B=(sum(g*W**(j+2)/(j+2) for j,g in enumerate(co)))
        return ((q-left)*A-B)/1.5
    return (S*(H(q)-H(p))).astype(np.int64)
def trial(rate,y,init,cutoff):
    old.RATE=rate
    a,b=old.grid,old.states
    h=1500000-1500*a+1000*b
    g=2000*y
    w=np.arange(-1000,1001,dtype=np.int64)
    xn=500000+1500*w-1000*b
    zn=564000+1414*w
    px=partial(xn,y,False,cutoff)
    pz=partial(zn,y,False,cutoff)
    nx=bonus(y,xn)+px
    nz=bonus(y,zn)+pz
    core=np.zeros((201,3002),dtype=np.int64)
    pos=np.zeros_like(h)
    if cutoff>=.45:
        for j,i in zip(*np.where((h>g+2500)&(h<239900))):
            pos[j,i]=supplement(int(h[j,i]),int(i),rate)
        core[:,:1001]=(pos*U+rate-1)//rate
    I=old.primitive(core)
    d=2*np.where((h>=g-2500)&(h<=244900),I(a,np.full_like(a,U))-I(a,np.clip(U-h,0,U))+2,0)
    T=core[188:,:1001]
    cap=int(np.max(T[:,:-1].sum(axis=1)+T[:,1:].sum(axis=1)))
    cap=(cap+3999)//4000
    p1=[supplement(1436000-1414*w,w,rate) for w in range(880,1001)]
    num=sum((i+493)*(q+r-2*cap-80) for i,(q,r) in enumerate(zip(p1,p1[1:]),880))
    hat=num*S//(32000*1169*(1000*rate+1))
    print('cutoff',cutoff,'core',cap,'hat',hat,'pos',int(pos.sum()),'charge',int(d.sum()),'extra',int(px.sum()),int(pz.sum()),flush=True)
    X=Z=np.full_like(core,S)
    R=S
    old.KNOTS=NEW
    cuts=[old.cut(i) for i in range(3)]
    G,W=old.geometry()
    low=105130;high=13918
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
        r=old.mass(old.primitive(Z),M,cuts[2],G,W)+gain-low-high+(2400 if cutoff>=.45 else 2490)+5750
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
    np.savez('replay/full_%d_%d_%d.npz'%(rate,y,cutoff*1e3),X=X,Z=Z,R=R)
if __name__=='__main__':
    init=np.load('replay/clip_weights.npz')['Wg']
    for y in map(int,sys.argv[3:]):trial(int(sys.argv[1]),y,init,float(sys.argv[2]))
