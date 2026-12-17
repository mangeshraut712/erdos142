"""Integer lower measure of supplementary lift at grid sizes dividing 1000."""
from third_simple import A
import numpy as np
def score(m,rate=560679):
 q=1000//m
 assert 1000==m*q and m%4==0
 t=np.arange(m//2,dtype=np.int64)[:,None]*q
 s=np.arange(m//4,dtype=np.int64)[None,:]*q
 v=492000+1497*(s+q)-80*t
 assert v.max()<2*460000-4
 total=0
 count=0
 top=0
 for r in range(0,500,q):
    ok=(t*1000>=1169*(r+q)-324000)&(s*1000>=1414*(t+q)-436000)
    h=np.zeros_like(v)
    for a,b,c,d,g in A[:2]:
        p=(a*1000+b*r+c*(t+(c<0)*q)+d*(s+q))//1000
        assert p.max()<700000
        h=np.maximum(h,(p*(2*g-v-4)-4*g)//(2*g-p))
    h[~ok]=0
    assert h.max()<=500000
    count+=int((h>0).sum())
    top=max(int(h.max()),top)
    # (276000-81*(s+q)+.73*h)*h*1e-12
    mass=h*(27600000-8100*(s+q)+73*h)
    total+=sum(map(int,mass.sum(axis=1)))
 # mu=(rate*1000+1)/1e9, normalized by 1/(256*mu^2)
 low=total*10**13//(m**3*256*(rate*1000+1)**2)
 print('mesh',m,count,top,total,low)
if __name__=='__main__':
 for m in [100,200,500]:score(m)
