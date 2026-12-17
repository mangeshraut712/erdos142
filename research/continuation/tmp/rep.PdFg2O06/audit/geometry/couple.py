from dualcut import *
import scipy.optimize as so, scipy.sparse as sp

def parts(W,cut=0):
    n=W.shape[1]//3
    r=(np.arange(2*n)+.5)/n-1;v=r[:,None]
    g=gbar(v,r,cut)
    x=density(r,g)
    dl=np.where(g<1,x,M-density(r,np.maximum(0,g-1)))
    dl=np.where(g>=2,0,dl)
    dh=np.where(g>0,x,0)
    wh=W[:,n:];wl=np.c_[W[:,:n]*0,W[:,:n]]
    return wh*dh/(4*lam),2*wl*dl/(4*lam)

def coarse(P,n):
    q=P.shape[0]//(2*n)
    return P.reshape(2*n,q,2*n,q).sum(axis=(1,3))
def lp(H,L,m,relax):
    h=coarse(H,m);l=coarse(L,m)
    I=np.arange(2*m); n=2*m
    x,y=np.ogrid[:n,:n]
    A=[];B=[];C=[]
    if relax:
        for a,b in zip(*np.where(l>0)):
            i,j=np.where((x<=2*a)&(x>2*a-n)&(y<=2*b)&(y>2*b-n))
            lft=i*n+j
            rgt=(2*a-i)*n+2*b-j
            ok=lft<=rgt
            A.extend(lft[ok]);B.extend(rgt[ok]);C.extend([n*n+a*n+b]*int(ok.sum()))
    else:
        for a,b in zip(*np.where(l>0)):
            for u in [2*a-1,2*a,2*a+1]:
              for v in [2*b-1,2*b,2*b+1]:
                i,j=np.where((x<=u)&(x>u-n)&(y<=v)&(y>v-n))
                lft=i*n+j
                rgt=(u-i)*n+v-j
                ok=lft<=rgt
                A.extend(lft[ok]);B.extend(rgt[ok]);C.extend([n*n+a*n+b]*int(ok.sum()))
    t=len(A)
    mat=sp.coo_matrix((np.tile([-1.,-1.,2.],t),(np.repeat(np.arange(t),3),np.c_[A,B,C].ravel())),shape=(t,2*n*n)).tocsr()
    u=np.r_[h.ravel(),-l.ravel()]
    grid=np.linspace(-1,1,n)
    W=np.c_[np.ones(n*n),np.repeat(grid,n),np.tile(grid,n)]
    x=np.r_[W,W]
    ds=x@np.linalg.solve(x.T@x,x.T@u)
    z=so.linprog(u*1.e-6,mat,np.zeros(t),bounds=(-1,1),options={'threads':1})
    print('LP',m,relax,t,-z.fun*1.e6,'total',u.sum(),'adjustment',x.T@u,flush=True)
    sol=z.x.reshape(2,n,n)
    pred=W@np.linalg.lstsq(W[h.ravel()>0],sol[0].ravel()[h.ravel()>0],rcond=None)[0]
    print('variation',sum((np.r_[h.ravel(),l.ravel()])*abs(z.x-np.tile(pred,2))),flush=True)
    if m<=8: print(np.where(h>0,sol[0],0.).round(1));print(np.where(l>0,sol[1],0.).round(1))
    return z
if __name__=='__main__':
   W,X1,XT=approx(160)
   for z,c in [(W,1),(X1,0),(XT,0)]:
    H,L=parts(z,c)
    for m,relax in [(8,False),(10,True),(16,True)]:
        lp(H,L,m,relax)
