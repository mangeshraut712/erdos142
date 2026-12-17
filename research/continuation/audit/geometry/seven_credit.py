"""Exact comparison data for the clipped terminal planes of the high input.

Rows represent the ordinary T comparison inside an added negative slice.
Coordinates and profile values use millionths except where the exterior
operator explicitly uses billionths.
"""
import numpy as np
assert __debug__
N=2000
D=10**6
M0=1420000
S=10**9
minorant=(240,300,365,435,507,581,655,728,798,868,931,
          988,1038,1082,1119,1150,1176,1199,1218,1234,1249)

def check_fixed(X):
    i=np.arange(1001,dtype=np.int64)
    p=np.array(minorant+(minorant[-1],),dtype=np.int64)
    b=(50-i%50)*p[i//50]+(i%50)*p[i//50+1]
    floor=b[None,:]*20000+700*np.arange(100,-1,-1,dtype=np.int64)[:,None]*(1000-i)
    gap=int((X[100:,:1001]-floor).min())
    assert gap>0
    return gap

def series():
    n=N
    assert n==2000
    grid=np.arange(n,dtype=np.int64)
    p=np.array(minorant,dtype=np.int64)
    assert np.all(np.diff(p)>0)
    y=10*((100-grid%100)*p[grid//100]+(grid%100)*p[grid//100+1])
    P=np.zeros((n,n+1),dtype=np.int64)
    for k in range(n):
        row=y+35*(n-grid-1)*(n-k-1)//n
        assert int(row.min())>0 and int(row.max())<2*D
        np.cumsum(row,out=P[k,1:])
    def integral(B,r,l,h):
        l=np.maximum(0,l)
        h=np.maximum(l,h)
        assert np.max(l)<=n and np.max(h)<2*n
        A=B[r,np.minimum(n,h)]-B[r,l]+np.maximum(0,h-n)*M0
        assert np.all((0<=A)&(A<2*n*D))
        return np.maximum(0,A*500//(563*n)-1)
    # Phi top is the least of the ordinary cut, its ceiling, and the
    # high endpoint sum bound. A one-millionth fee covers all tiny gaps.
    E=np.zeros_like(P)
    for i in range(n):
        W=5*n+15*grid-i
        low=(W+15-10*n+9)//10
        high=np.minimum(np.minimum((W-1)//10,(439*n+1500*grid)//1000),1912*n//1000)
        np.cumsum(integral(P,grid,low,high),out=E[i,1:])
    # Eta is only clipped by the ordinary ceiling. The sigma window
    # starts at .15 to make the auxiliary shifted residue nonnegative.
    G=np.zeros(912,dtype=np.int64)
    for t in range(912):
        lo=max(300,(43*(t+1)-138*n//10+29)//30)
        hi=min(n,(416*n+1500*t)//1000)
        assert 0<=lo<hi<=n
        j=grid[lo:hi]
        W=5*n+15*j-t
        low=(W+15-10*n+9)//10
        top=np.minimum((W-1)//10,1912*n//1000)
        A=integral(E,j,low,top)
        G[t]=max(0,int(A.sum())*500//(563*n)-1)
    assert int(G.min())>0 and int(G.max())<800000
    return G,int(E.sum())

def continuation(raw,G):
    k=D//N
    pre=lambda v:np.concatenate(([0],np.cumsum(v,dtype=np.int64)))
    A=pre(G)
    B=pre(G*(2*np.arange(len(G),dtype=np.int64)+1))
    H=np.r_[G,0]
    assert 2*600000*len(G)*800000*k<2**63
    assert len(G)**2*800000*k**2<2**63
    def J(q):
        i=np.minimum(q//k,len(G))
        return (2*q*A[i]-k*B[i])*k+(q-k*i)**2*H[i]
    q=600000-100*np.arange(2001,dtype=np.int64)
    assert not np.any(raw%2)
    r=np.minimum(q,np.maximum(0,q+3*raw//2))
    return (J(q)-J(r))//3378000000

def full(raw):
    Z=np.maximum(0,144000-100*np.arange(2001,dtype=np.int64))
    assert not np.any(raw%2)
    R=np.minimum(Z,np.maximum(0,Z+3*raw//2))
    def F0(w):return w*w*(60*963200+19*w)
    assert 144000**2*(60*963200+19*144000)<2**63
    return (F0(Z)-F0(R))//202680000000

def fee(raw):
    r=np.arange(-1000,1001,dtype=np.int64)
    top=2000000-100*r
    assert not np.any(raw%2)
    bot=np.minimum(top,500000-100*r+3*raw//2)
    def powers(x):
        y=min(x,1912000)
        def C(p,a):
            t=max(0,215*y-a)
            return t**p+p*t**(p-1)*215*(x-y)
        t=max(0,y-D)
        return [(5*t*(t+2*(x-y)))//10**7,
                (C(3,266250000)-C(3,286650000))//693375000000000000,
                C(4,349700000)//43335937500000000000000000]
    def L(v):
        a,ix=np.unique(v,return_inverse=True)
        b=np.array([sum(powers(int(x))) for x in a],dtype=np.int64)
        return b[ix].reshape(v.shape)
    return L(top)-L(bot)+3

def low(raw,G):
    # raw is the lower end U(v,w)-1 and w increases by .001.
    ext=np.pad(raw,[(0,0),(1000,0)])
    return (full(ext)+continuation(ext,G))[:,1000:]*2

def zstrip(G):
    values=low((1414*np.arange(1001,dtype=np.int64)-436000)[None,:],G)[0]
    return sum((1000*int(values[i])//563)*min(1169,2*(i+492)) for i in range(1,309))//(128000*1169)

def terminal(G):
    # Lower and upper limits in millionths, using a fixed −2ν ceiling.
    j=np.arange(1001,dtype=np.int64)
    lower=np.maximum(-218000,1414*j-435998)
    A=low(lower[None,:],G)[0]//2
    B=low(np.full((1,len(j)),-2,dtype=np.int64),G)[0]//2
    C=A-B-3
    assert int(C[1:309].min())>0
    return sum(min(1169,2*(i+323))*int(C[i]) for i in range(1,309))*1000//(64*1000*2*1169*563)

if __name__=='__main__':
    W=564000+1414*np.arange(-1000,1001,dtype=np.int64)
    G,E=series()
    print('zstrip',zstrip(G))
    print('included cells',len(G))
    print('cell sum, maximum and auxiliary prefix sum',int(G.sum()),int(G.max()),E)
    print('full, partial and fee sums in Z',int(full(W).sum()),
          int(continuation(W,G).sum()),int(fee(W).sum()))
