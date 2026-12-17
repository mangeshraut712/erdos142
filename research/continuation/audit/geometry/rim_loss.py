"""Direct upper areas for deleting portions of H and Q on a moving plane."""
from functools import lru_cache
import numpy as np
assert __debug__
U,S=10**6,10**9
SPAN=443
DT=2000
@lru_cache(maxsize=1)
def lengths():
    # Fixed lower endpoints a of the 3000 interpolating cells.
    a=1000*np.arange(3000,dtype=np.int64)
    A=4300*np.arange(1,SPAN+1,dtype=np.int64)[:,None]-768500
    common=(2*(a-A))//3
    high=np.minimum(U,(1000*(a-675000)+1168)//1169)
    low=np.minimum(U//2,(1000*(a+325000)+1168)//1169)
    low=np.minimum(low,(1000*(676000-a)+512)//513)
    rim=np.maximum(0,270000+3000*(np.arange(1,SPAN+1,dtype=np.int64)-SPAN))
    width=np.maximum(0,high-np.maximum(-U,np.minimum(common,U-rim[:,None])))
    width+=np.maximum(0,low-np.maximum(0,common))
    assert width.shape==(443,3000) and 0<=int(width.min())
    assert 0<int(width.sum(axis=1).max())<=15*10**8
    return width

def density(Z):
    assert int(Z.max())<=4*S and int(Z.min())>0
    assert np.all(Z==Z[:1,:])
    z=Z[0]
    top=np.maximum(z[:-1],z[1:])
    top=np.delete(top,1000)
    width=lengths()
    rim=np.maximum(0,270000+3000*(np.arange(1,SPAN+1,dtype=np.int64)-SPAN))
    assert 4*S*15*10**8+16000*S*1200+11360*S+270000*2880*S<2**63
    d=(width@top+16000*S*1200+rim*2880*S+11360*S-1)//(11360*S)
    assert 0<int(d.min())<=int(d.max())<300000
    return d

def primitive(d):
    # Positive-part squares collected by first moments at completed bins.
    P=np.r_[0,d.cumsum()]
    T=np.r_[0,(d*(2*np.arange(SPAN)+1)).cumsum()]
    V=np.r_[d,0]
    assert 2*1110000*SPAN*300000*DT<2**63
    assert SPAN**2*300000*DT**2<2**63
    def B(x):
        assert 0<=x.min()<=x.max()<=2110000
        u=np.maximum(0,x-U)
        i=np.minimum(u//DT,SPAN)
        return DT*(2*u*P[i]-DT*T[i]) + V[i]*(u-DT*i)**2
    return B

def charge(d,raw):
    B=primitive(d)
    start=610000-100*np.arange(2001,dtype=np.int64)
    assert 0==int((raw%2).max())
    m=B(start+1500000)-B(start+3*np.clip(raw,0,U)//2)
    assert m.min()>=0
    return (m+3*S-1)//(3*S)

if __name__=='__main__':
    top=lengths()
    print('width sums',top.sum(axis=1).min(),top.sum(axis=1).max())
    print('4*mu^3 floor',4*562**3,710000000)
