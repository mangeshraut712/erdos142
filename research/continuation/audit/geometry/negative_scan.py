from time import monotonic
import numpy as np
from fractions import Fraction as F
import high_cert
old=high_cert.old
from new_profile import KNOTS
def scan():
    old.NODES=KNOTS
    n,j,s,unit=old.N,old.J,old.BASE,old.UNIT
    weights,count,add=old.extra_cells()
    plans=[old.cut(i) for i in range(3)]
    G,W=old.geometry()
    for RATE in range(560679,560687):
        old.RATE=RATE
        X=Z=np.full((2*j+1,3*n+2),s,dtype=np.int64)
        R=s
        a0=old.supplements(0)
        credit=np.zeros_like(X)
        credit[:,:n+1]=(a0*unit+RATE-1)//RATE
        P=old.primitive(credit)
        hh=(2*unit-492*n)-1497*old.grid+80*old.states*old.D
        top=P(old.grid,np.full_like(old.grid,unit))
        base=P(old.grid,(unit-hh).clip(0,unit))
        d0=2*np.where((hh>=-2400)&(hh<=244800),top-base+2,0)
        neg=np.maximum(3450-8*np.arange(2*n+1,dtype=np.int64),0)**2*104000//(4*1497*561)
        for step in range(41):
            M=R*unit//RATE
            I=old.primitive(X)
            z=old.ordinary(I,M,plans[1])
            x=old.ordinary(I,M,plans[0])
            x[:,:n+1]+=4*a0-d0
            for A in (x,z):A[:,n+1:]+=neg
            gain=old.extra_mass(X,weights)
            r=old.mass(old.primitive(Z),M,plans[2],G,W)+gain-103583+2500+5800
            if step==40: break
            X=(x-1600)*unit//(4*RATE)
            Z=(z-1600)*unit//(4*RATE)
            R=(r-320)*unit//RATE
        gaps=[int(np.min((a*unit-b*(4*RATE))//(4*unit))) for a,b in [(x,X),(z,Z)]]
        gaps.append((r*unit-R*RATE)//unit)
        u=np.arange(40,61,dtype=np.int64)[:,None]*10
        v=np.arange(120,451,dtype=np.int64)[None,:]
        B=278692*10**6+(1404124*v-75628*u)*1000+396183*v*v-50737*u*v+1743*u*u
        gap=int(np.min(B-1000*X[140:161,120:451]))
        print('trial',RATE,R,gaps,gap,X[97:101,534:570].min(),flush=True)
        if min(gaps[:2])<310:break
if __name__=='__main__': scan()
