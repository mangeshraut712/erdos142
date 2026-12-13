"""Independent integer test of the window certificate, without relying on iteration.
Accepts one positional argument, the table printed by window.cpp.
"""
from pathlib import Path
import hashlib
import sys

import numpy as np

if not __debug__:
    sys.exit("Enable assertions")
B=479
A=702
N=32
E=np.array([702+5*i for i in range(32)]+[2*B],dtype=np.int64)
Q=B*B
assert A**3-A**2*B-B**3 < 0
assert (A+1)**3-(A+1)**2*B-B**3 > 0
assert 8*99**208<100**208

def up(x,y):
    return -((-x)//y)

def main(path):
    W=np.loadtxt(path,dtype=np.int64)
    assert W.shape==(N*N,B)
    W=W.reshape(N,N,B)
    assert 1<=W.min()<=W.max()<=10**7 and np.all(np.diff(E)>0)
    # No intermediate product in the inequalities reaches 10^16.
    assert 200*B**2*10**7<10**16<np.iinfo(np.int64).max
    table=np.tile(W.max(axis=(0,1)),6)
    ranges=[table]
    for step in range(11):
        r=ranges[-1]
        ranges.append(np.maximum(r,np.roll(r,-(1<<step))))
    lookup=np.stack(ranges)
    order=np.array([0]+[n.bit_length()-1 for n in range(1,6*B+1)])
    def periodic(a,b,q):
        l=a//q
        r=up(b,q)
        assert np.all(0<=l) and np.all(l<r) and np.all(r<=4*B)
        j=order[r-l]
        return np.maximum(lookup[j,l],lookup[j,r-(1<<j)])

    h=np.arange(A,2*B,dtype=np.int64)[:,None]
    i=np.arange(B,dtype=np.int64)[None,:]
    l=h//2
    diff=(i-l)%B
    high=i>l
    lo,hi=(i*h)//B,up((i+1)*(h+1),B)
    assert np.all(1<=hi-lo) and np.all(hi-lo<=4)
    choices=[np.minimum(lo+s,hi-1)%B for s in range(4)]
    actual=np.zeros_like(W)
    h_id=np.arange(2*B-A)
    for y in range(N):
        for z in range(N):
            g=W[y,z]
            c=E[y]*E[z]
            d=E[y+1]*E[z+1]
            fit=np.count_nonzero(d*(h+1)<=4*B*Q)
            candidates=up(g[h-B],2)+np.maximum(g[diff],g[diff-1])
            U=np.broadcast_to(g,(len(h),B)).copy()
            if fit:
                j=h[:fit]
                low=periodic(c*i,d*(i+1),Q).ravel()
                x=periodic(np.maximum(B*Q,c*(j-B)),d*(j+1-B),Q)
                y0=periodic(4*B*Q-d*(j+1),4*B*Q-c*j,2*Q)
                # The first fit rows use the sharper estimate, including the
                # separate estimate on the half of the interval.
                charge=up(B*((j+1)*x+2*(j+1-B)*y0),2*c)
                v=diff[:fit]
                first=charge+np.maximum(g[v],g[v-1])
                second=up(B*(B*np.maximum(low[v],low[v-1])+(i+1)*x+(2*i+2-B)*y0),c)
                candidates[:fit]=np.minimum(candidates[:fit],np.minimum(first,second))
                cost=np.maximum.accumulate(x+2*y0,axis=0)
                direct=up(B*(B*low+(i+1)*cost),c)
                U[:fit]=np.minimum(U[:fit],direct)
            P=np.maximum.accumulate(np.where(high,candidates,0),axis=0)
            U=np.where(high,np.minimum(U,P),U)
            assert np.all(0<U) and np.all(U<=g)
            # Direct check of every fractional cell and every combination
            # of the two next bins, independent of the generator.
            terms=[U[h_id[:,None],cols] for cols in choices]
            maxcell=np.maximum.reduce(terms)
            for row in terms:
                assert np.all(row<=maxcell)
            base=U[h_id,2*B-1-h[:,0]][:,None]
            rhs=up(B*maxcell+(i+1)*base,h)
            local=np.maximum.reduceat(rhs,E[:-1]-A,axis=0)
            actual[:,y,:]=np.maximum(actual[:,y,:],local)
    gap=99*W-100*actual
    assert (W.size,W.sum(),W.min(),W.max()) == (490496,286540840617,22680,1113615)
    assert gap.min()==697
    assert (A+5)**2*(A+1-B)>B**3
    print("Entries, sum, min, max",W.size,W.sum(),W.min(),W.max())
    print("Cell comparisons",N*N*B*(2*B-A))
    print("Margin, location",gap.min(),tuple(map(int,np.unravel_index(gap.argmin(),gap.shape))))
    print("Table SHA-256",hashlib.sha256(path.read_bytes()).hexdigest())
if __name__=="__main__":
    main(Path(sys.argv[1]))
