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
from nested_credit import nested,added,bounds
from no_pole_shear import schedule,Qco
def trial(rate,delta,branch,init,cutoff):
    y=66
    A=schedule(delta,mode=branch,minimum=cutoff)
    A[np.arange(len(A))/800<cutoff]=0
    D=(Qco+610000 if branch=='none' else 610000 if branch=='first' else 0)
    f=np.arange(0,60001)/1e5
    t=(np.arange(len(A))+.5)/800
    table=np.concatenate([(np.maximum(0,q[:,None]-t)*A).sum(axis=1)/(3*.561*800) for q in np.array_split(f,60)])
    def partial(raw,y,small,cutoff):
        r=w/1000
        q=.5-.1*r
        p=q+1.5*np.minimum(raw/U,0)
        gain=(np.interp(q,f,table)-np.interp(p,f,table))*S
        lo=1+2*cutoff
        bot=np.maximum(0,raw/U)*1.5+.5-.1*r-lo
        top=2-.1*r-lo
        def L(x):return (np.maximum(0,x)**2-np.maximum(0,x+lo-1.934)**2)/3
        loss=np.maximum(0,L(top)-L(bot))*D/(4*.56**3)
        return (gain-loss).astype(np.int64)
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
    print('branch',branch,delta,cutoff,'A',A.sum()/800,'net',int(px.sum()),int(pz.sum()),flush=True)
    pos=0;d=0
    X=Z=np.full_like(core,S)
    R=S
    old.KNOTS=NEW
    cuts=[old.cut(i) for i in range(3)]
    G,W=old.geometry()
    low=105130;high=13918
    d*=0
    L=np.maximum(0,g-2*h)-np.maximum(0,-h)
    q=np.where(2*h<g,195*((g-h)**2-np.maximum(0,h)**2),0)
    for step in range(41):
        M=R*U//rate
        I=old.primitive(X)
        x=old.ordinary(I,M,cuts[0])
        z=old.ordinary(I,M,cuts[1])
        fee=(L*(M-1258000000)+q+U-1)//U
        x[:,:1001]+=4*pos-d-fee
        x[:,1001:]+=nx
        z[:,1001:]+=nz
        gain=old.extra_mass(X,init)
        r=old.mass(old.primitive(Z),M,cuts[2],G,W)+gain-low-high+(2540)+5750
        if step<40:X,Z,R=(x-1800)*U//(4*rate),(z-1800)*U//(4*rate),(r-320)*U//rate
    print('rate',rate,'y',y,'M',M,'R',R,'gain',gain,'low',low,'high',high,
          'margins',int((x*U-4*rate*X).min()//(4*U)),int((z*U-4*rate*Z).min()//(4*U)),(r*U-rate*R)//U,flush=True)
    tail=(X[188:201,760:1001]-390000*(np.arange(760,1001)-1000)).min()
    rect=(X[90:101,467:601]-950000*(np.arange(467,601)-500)).min()
    t=np.arange(40,61,dtype=np.int64)[:,None]*10
    b=np.arange(120,451,dtype=np.int64)[None,:]
    B=278692*10**6+(1404124*b-75628*t)*1000+396183*b*b-50737*t*b+1743*t*t
    poly=(203*B//200-1000*X[140:161,120:451]).min()
    cap=(41*(290000000-700000*np.arange(9,38)[:,None]+1560000*np.arange(86))//40-X[109:138,:86]).min()
    print('dw',max(int(np.max(abs(np.diff(X[:,1001:])))),int(np.max(abs(np.diff(X[:,:1001]))))), 'dv',int(np.max(abs(np.diff(X,axis=0)))),'tail',tail,'rect',rect,'poly',poly,'cap',cap,flush=True)
    np.savez('replay/noshear_%d_%s_%d_%d.npz'%(rate,branch,delta*1000,cutoff*1e3),X=X,Z=Z,R=R)
if __name__=='__main__':
    init=np.load('replay/clip_weights.npz')['Wg']
    for c in map(float,sys.argv[4:]):trial(int(sys.argv[1]),float(sys.argv[2]),sys.argv[3],init,c)
