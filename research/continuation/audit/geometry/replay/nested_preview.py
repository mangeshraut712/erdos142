"""Integer lower integration over a succession of projected low coordinates."""
import numpy as np
N=2000
D=10**6
M0=1425000
S0=10**9
P0=(209,270,336,406,480,556,634,714,795,867,
    933,992,1044,1089,1127,1158,1185,1207,1226,1242,1250)
def bounds(X):
    i=np.arange(1001)
    p=np.array(P0+[P0[-1]] if isinstance(P0,list) else P0+(P0[-1],))
    b=(50-i%50)*p[i//50]+(i%50)*p[i//50+1]
    floor=b[None,:]*20000+700*np.arange(100,-1,-1)[:,None]*(1000-i)
    return int((X[100:,:1001]-floor).min())

def nested(n=N, c=.2495):
    assert n%200==0 and n%16==0 and D%n==0 and n<=5000
    a=n*3//4; b=n*11//16; d=n*19//20; stop=467000*n//D
    assert stop*D==467000*n
    p=np.array(P0,dtype=np.int64)
    grid=np.arange(n,dtype=np.int64)
    m=n//20
    y=(1000*(((m-grid%m)*p[grid//m]+(grid%m)*p[grid//m+1]))//m)
    z=70000*(n-grid-1)//n
    pre=lambda v:np.concatenate(([0],np.cumsum(v,dtype=np.int64)))
    Y,Z=pre(y),pre(z)
    def clip(X):return np.minimum(np.maximum(X,0),2*n)
    def integrate(A,i): # A lower cell sums in millionths
        return np.maximum(0,(A*500)//(561*n)-1)
    def direct(k,i,j):
        # lower prefix via aggregated first slope after spatial rounding
        i=clip(i)
        j=np.maximum(i,clip(j))
        f=np.minimum(i,n); g=np.minimum(j,n)
        A=Y[g]-Y[f]+((n-k-1)*(Z[g]-Z[f]))//n+M0*(j-i+f-g)
        return integrate(A,k)
    def W(i,j):
        B=5*n+15*j-i
        return B-1,B+15
    # The first accumulator has rows indexed by eta, columns by phi.
    def table(size):
        return np.zeros((size,n+1),dtype=np.int64)
    C=table(a)
    for t in range(a):
        lo,hi=W(t,grid[:b])
        v=direct(grid[:b],(hi-10*n+9)//10,(lo-5*n)//10)
        C[t,1:b+1]=v
        C[t,b+1:]=y[b:]+z[b:]*(n-1-t)//n
        np.cumsum(C[t],out=C[t])
    # The second accumulator has rows indexed by sigma, columns by eta.
    E=table(a)
    for s in range(a):
        r=grid[:a]
        lo,hi=W(s,r)
        I=np.maximum(0,(hi-10*n+9)//10)
        J=np.maximum(I,np.minimum((lo)//10,(1500000*r-39500*n)//D))
        A=C[r,np.minimum(J,n)]-C[r,I]+M0*np.maximum(0,J-n)
        E[s,1:a+1]=integrate(A,r)
        r=grid[a:]
        lo,hi=W(s,r)
        E[s,a+1:]=direct(r,(hi-10*n+9)//10,np.minimum(lo//10,(1500000*r+439000*n)//D))
        np.cumsum(E[s],out=E[s])
    # The third accumulator depends on tau alone.
    G=np.zeros(stop,dtype=np.int64)
    for t in range(stop):
        L=max(0,(43*(t+1)-138*n//10+29)//30)
        H=(1500000*t+int(round(c*D))*n)//D
        assert 0<=L<=H<=d
        r=grid[L:min(a,H)]
        lo,hi=W(t,r)
        I=np.maximum(0,(hi-10*n+9)//10)
        J=np.maximum(I,(1500000*r-44750*n)//D)
        B=E[r,np.minimum(J,n)]-E[r,I]+M0*np.maximum(0,J-n)
        u=integrate(B,r).sum()
        r=grid[a:H]
        lo,hi=W(t,r)
        u+=direct(r,(hi-10*n+9)//10,(1500000*r+372500*n)//D).sum()
        G[t]=integrate(u,t)
    return G,int(C.sum()),int(E.sum())

def added(raw,G,n=N):
    k=D//n
    pre=lambda v:np.concatenate(([0],np.cumsum(v,dtype=np.int64)))
    A=pre(G)
    B=pre(G*(2*np.arange(len(G))+1))
    H=np.r_[G,0]
    def J(q):
        i=np.minimum(q//k,len(G))
        return (2*q*A[i]-k*B[i])*k+(q-k*i)**2*H[i]
    q=600000-100*np.arange(2001,dtype=np.int64)
    r=np.minimum(q,np.maximum(0,q+3*raw//2))
    return (J(q)-J(r))//3366000000

if __name__=='__main__':
    import sys
    X=np.load('replay/lift_560778_66_200.npz')['X']
    print('gap',bounds(X))
    for n in [2000,4000]:
        G,c,e=nested(n);print('n',n,len(G),c,e)
        print(G[::n//40],G.min(),G.max(),int(G.sum()),G.sum()/n/D)
        print('jump',G.sum()/n/D/1.122+(2*.97865*.133+.95*.133**2)/(4*.561))
        w=np.arange(-1000,1001,dtype=np.int64)
        r=564000+1414*w
        b=added(r,G,n)
        print('high',int(b.sum()),b[:1001:100])
