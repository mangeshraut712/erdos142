"""Exact lower Riemann sums for the mixed positive-wrap exclusion.

The independent C++ check uses streaming rows and a sweep in the exterior
index. All rates and profile values here are in millionths. No numerical
packages beyond integer NumPy arrays are needed.
"""
import numpy as np
assert __debug__
N=2000
D=10**6
M0=1425000
P0=(209,270,336,406,480,556,634,714,795,867,
    933,992,1044,1089,1127,1158,1185,1207,1226,1242,1250)

def bounds(X):
    """Knot check for the externally fixed piecewise bilinear minorant."""
    i=np.arange(1001,dtype=np.int64)
    p=np.array(P0+(P0[-1],),dtype=np.int64)
    b=(50-i%50)*p[i//50]+(i%50)*p[i//50+1]
    floor=b[None,:]*20000+700*np.arange(100,-1,-1,dtype=np.int64)[:,None]*(1000-i)
    gap=int((X[100:,:1001]-floor).min())
    assert gap>0
    return gap

def nested():
    n=N
    a=n*3//4
    b=n*11//16
    stop=467000*n//D
    assert n==2000 and stop==934
    p=np.array(P0,dtype=np.int64)
    assert np.all(np.diff(p)>0)
    grid=np.arange(n,dtype=np.int64)
    m=n//20
    y=10*((m-grid%m)*p[grid//m]+(grid%m)*p[grid//m+1])
    # P[k,1+i]-P[k,i] is a cell lower bound after a pointwise floor.
    P=np.zeros((n,n+1),dtype=np.int64)
    for k in range(n):
        row=y+35*(n-grid-1)*(n-k-1)//n
        np.cumsum(row,out=P[k,1:])
    assert 0<int(np.diff(P[0]).min()) and int(P.max())<=2*D*n
    def integrate(A):
        # Divide by 2 mu K with mu rounded up to .561 and subtract
        # a millionth to cover all missing tiny boundary lengths.
        assert np.all((A>=0)&(A<4*n*D))
        return np.maximum(0,(A*500)//(561*n)-1)
    def direct(k,i,j):
        i=np.maximum(i,0)
        j=np.maximum(i,j)
        assert np.all(i<=n) and np.all(j<=2*n)
        return integrate(P[k,np.minimum(j,n)]-P[k,i]+M0*np.maximum(0,j-n))
    def W(i,j):
        B=5*n+15*j-i
        return B-1,B+15
    # C is a prefix over phi for each eta. The last slot on a row is
    # the full sum over phi < 1. Its free part is added separately.
    C=np.zeros((a,n+1),dtype=np.int64)
    for t in range(a):
        lo,hi=W(t,grid[:b])
        v=direct(grid[:b],(hi-10*n+9)//10,(lo-5*n)//10)
        C[t,1:b+1]=v
        C[t,b+1:]=np.diff(P[t,b:])
        np.cumsum(C[t],out=C[t])
    assert 0<int(C.max())<4*n*D
    # E is a prefix over eta for each sigma. The two regions correspond
    # to eta below or above .75, respectively.
    E=np.zeros_like(C)
    for s in range(a):
        r=grid[:a]
        lo,hi=W(s,r)
        I=np.maximum(0,(hi-10*n+9)//10)
        J=np.maximum(I,np.minimum(lo//10,(1500000*r-39500*n)//D))
        A=C[r,np.minimum(J,n)]-C[r,I]+M0*np.maximum(0,J-n)
        E[s,1:a+1]=integrate(A)
        r=grid[a:]
        lo,hi=W(s,r)
        E[s,a+1:]=direct(r,(hi-10*n+9)//10,np.minimum(lo//10,(1500000*r+439000*n)//D))
        np.cumsum(E[s],out=E[s])
    assert 0<int(E.max())<4*n*D
    # Only the final 934 entries are needed at the actual high cut.
    G=np.zeros(stop,dtype=np.int64)
    for t in range(stop):
        L=max(0,(43*(t+1)-138*n//10+29)//30)
        H=(1500000*t+249500*n)//D
        assert 0<=L<=H<=n*19//20
        r=grid[L:min(a,H)]
        lo,hi=W(t,r)
        I=np.maximum(0,(hi-10*n+9)//10)
        J=np.maximum(I,(1500000*r-44750*n)//D)
        B=E[r,np.minimum(J,n)]-E[r,I]+M0*np.maximum(0,J-n)
        u=integrate(B).sum()
        r=grid[a:H]
        lo,hi=W(t,r)
        u+=direct(r,(hi-10*n+9)//10,(1500000*r+372500*n)//D).sum()
        G[t]=integrate(u)
    assert int(G.min())>0 and int(G.max())<300000
    return G,int(C.sum()),int(E.sum())

def added(raw,G):
    """Integrate the positive parts using their two prefix moments."""
    k=D//N
    pre=lambda v:np.concatenate(([0],np.cumsum(v,dtype=np.int64)))
    A=pre(G)
    B=pre(G*(2*np.arange(len(G),dtype=np.int64)+1))
    H=np.r_[G,0]
    assert 2*600000*N*300000*k<2**63
    assert len(G)**2*300000*k**2<2**63
    def J(q):
        i=np.minimum(q//k,len(G))
        return (2*q*A[i]-k*B[i])*k+(q-k*i)**2*H[i]
    q=600000-100*np.arange(2001,dtype=np.int64)
    assert not np.any(raw%2)
    r=np.minimum(q,np.maximum(0,q+3*raw//2))
    return (J(q)-J(r))//3366000000

if __name__=='__main__':
    G,c,e=nested()
    print('prefix sums',c,e)
    print('minimum, maximum, aggregate',int(G.min()),int(G.max()),int(G.sum()))
    print('credit in Z',int(added(564000+1414*np.arange(-1000,1001),G).sum()))
