"""Exploring the lower-lift restriction on the positive side of T^+."""
from nested_credit import P0,np
N=2000
C=1934
D=10**6
M0=1420000
S=10**9
minorant=tuple(i-2 for i in P0)
def check_fixed(X):
    i=np.arange(1001,dtype=np.int64)
    p=np.array(minorant+(minorant[-1],),dtype=np.int64)
    b=(50-i%50)*p[i//50]+(i%50)*p[i//50+1]
    floor=b[None,:]*20000+700*np.arange(100,-1,-1,dtype=np.int64)[:,None]*(1000-i)
    return int((X[100:,:1001]-floor).min())
def nested(first=150,shear=False,delta=0):
    n=N
    grid=np.arange(n,dtype=np.int64)
    stop=C-1000
    p=np.array(minorant,dtype=np.int64)
    y=10*((100-grid%100)*p[grid//100]+(grid%100)*p[grid//100+1])
    P=np.zeros((n,n+1),dtype=np.int64)
    for k in range(n):
        row=y+35*(n-grid-1)*(n-k-1)//n
        np.cumsum(row,out=P[k,1:])
    def integral(B,r,l,h):
        l=np.maximum(0,l);h=np.maximum(l,h)
        assert np.max(l)<=n and np.max(h)<2*n
        A=B[r,np.minimum(n,h)]-B[r,l]+np.maximum(0,h-n)*M0
        return np.maximum(0,A*500//(562*n)-1)
    E=np.zeros_like(P)
    for i in range(n):
        W=5*n+15*grid-i
        low=(W+15-10*n+9)//10
        high=np.minimum(np.minimum((W-1)//10,(439*n+1500*grid)//1000),C*n//1000)
        np.cumsum(integral(P,grid,low,high),out=E[i,1:])
    G=np.zeros(stop,dtype=np.int64)
    for t in range(first,stop):
        lo=max(0,(43*(t+1)-138*n//10+29)//30)
        hi=((34000-15*C)*n//2+15000*t)//10000-delta
        j=grid[lo:hi]
        W=5*n+15*j-t
        low=(W+15-10*n+9)//10
        top=(3725*n+15000*j)//10000
        if shear:top=np.minimum(((6450+C)*n//2+15000*(j+delta)-1000*(t+1))//10000,(W-1)//10)
        A=integral(E,j,low,top)
        G[t]=max(0,int(A.sum())*500//(562*n)-1)
    return G,int(E.sum())
def continuation(raw,G):
    k=D//N
    pre=lambda v:np.concatenate(([0],np.cumsum(v,dtype=np.int64)))
    A=pre(G)
    B=pre(G*(2*np.arange(len(G),dtype=np.int64)+1))
    H=np.r_[G,0]
    def J(q):
        i=np.minimum(q//k,len(G))
        return (2*q*A[i]-k*B[i])*k+(q-k*i)**2*H[i]
    q=600000-100*np.arange(2001,dtype=np.int64)
    assert not np.any(raw%2)
    r=np.minimum(q,np.maximum(0,q+3*raw//2))
    return (J(q)-J(r))//3372000000
def full(raw):
    Z=np.maximum(0,(1100000-500*C)-100*np.arange(2001,dtype=np.int64))
    A=1007000-475*(2000-C)
    R=np.minimum(Z,np.maximum(0,Z+3*raw//2))
    def F0(w):return w*w*(60*A+19*w)
    return (F0(Z)-F0(R))//202320000000
def fee(raw,first=150):
    # 0.013*( (a-top)_+² - (b-top)_+² - (a-bottom)_+² + (b-bottom)_+² )/3
    r=np.arange(-1000,1001,dtype=np.int64)
    top=2000000-100*r
    bot=np.minimum(top,500000-100*r+3*raw//2)
    t=D+first*1000
    def L(x):return np.maximum(0,x-t)**2-np.maximum(0,x-1000*C)**2
    return (13*(L(top)-L(bot))+2999999)//3000000
if __name__=='__main__':
    W=564000+1414*np.arange(-1000,1001,dtype=np.int64)
    for first in (0,100,150,200):
        for shear in (False,True):
            G,E=nested(first,shear)
            print(first,shear,G.min(),G.max(),G.sum(),E,full(W).sum(),continuation(W,G).sum(),fee(W,first).sum(),(continuation(W,G)-fee(W,first)).sum())
