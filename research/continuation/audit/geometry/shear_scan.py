"""Exploratory affine free-input shear. No certificates."""
import numpy as np, sys
from nested_credit import P0
n=800
grid=np.arange(n)
t=grid/n
a=.75
b=.6875
M=1.425
U=.561
P=np.interp(t,np.arange(21)/20,np.array(P0)/1000)+.07*(1-t[:,None]-1/n)*(1-t[None,:]-1/n)
def pref(A):
    return np.column_stack([np.zeros(len(A)),np.cumsum(A,axis=1)/n])
def rows(X,i):
    return (X[1:]-X[:-1])*n
def integ(B,r,A,Z):
    i=np.minimum(n,np.ceil(np.maximum(A,0)*n).astype(int))
    j=np.maximum(i,np.floor(Z*n).astype(int))
    return (B[r,np.minimum(n,j)]-B[r,i]+M*np.maximum(0,j/n-1))/(2*U)
def W(i,j):
    l=.5+1.5*(j+1)/n-.1*i/n-1
    h=.5+1.5*j/n-.1*(i+1)/n
    return l,h
def precompute():
    p=pref(P)
    C=P.copy()
    for i in grid:
        l,h=W(i,grid[t<b]);C[i,t<b]=integ(p,grid[t<b],l,h-.5)
    c=pref(C)
    # E0 for possible Q, E1 for pure H. Cap all b windows at 1.934.
    E0=P.copy()
    E1=P.copy()
    for i in grid:
        l,h=W(i,grid)
        E1[i]=integ(p,grid,l,np.minimum(np.minimum(h,1.934),.439+1.5*t))
        E0[i,t>=a]=E1[i,t>=a]
        E0[i,t<a]=integ(c,grid[t<a],l[t<a],np.minimum(h[t<a],-.0395+1.5*t[t<a]))
    return p,pref(E0),pref(E1)
p,Q,H=precompute()
def attempt(delta,C=1.934,shear=True,pure=False,lastq=True):
    stop=(C-1)/2
    b0=1.7-.75*C-delta
    out=[]
    for i in grid[t+1/n<=stop]:
        l=max(0,43*(i+1)/(30*n)-.46,-delta)
        h=b0+1.5*i/n
        low=max(0,int(np.ceil(l*n)))
        hi=min(n,max(low,int(np.floor(h*n))))
        r=np.arange(low,hi)
        L,R=W(i,r)
        q=r/n+delta
        qpart=q<.75 if not pure else q<-10
        lost=np.where(qpart,-.04475,.3725)+1.5*q
        if shear:lost=lost+.05*(C-1)-.1*(i+1)/n
        if lastq:lost=np.minimum(lost,R)
        vals=integ(H,r,L,lost)
        vals[qpart]=integ(Q,r[qpart],L[qpart],lost[qpart])
        out.append(vals.sum()/(2*U*n))
    A=np.array(out)
    gain=(A*(.54-(np.arange(len(A))+.5)/n)).sum()/n
    return np.array([gain,A.sum()/n]+[A[int((len(A)-1)*x)] for x in (.1,.3,.5,.7,.9,1)])
if __name__=='__main__':
    np.set_printoptions(precision=6,suppress=True)
    print('baseline',attempt(0,shear=False))
    print('shear pure',attempt(.06,pure=True))
    for s in np.arange(-.12,.321,.02):
        print(round(s,3),attempt(s))
