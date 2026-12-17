from cells_credit import minorant
import numpy as np
def gain(n=500, shift=0, tight=True, b=.1):
    y=np.arange(n)/n
    p=np.interp(y,np.arange(21)/20,np.array(minorant)/1000)
    M=1.420
    a=y[None,:]
    r=y[:,None]
    W=.510+1.5*a-.1*r
    mu=.563
    def I(Q,L,H):
        z=np.concatenate([np.zeros((n,1)),np.cumsum(Q,axis=1)/n],axis=1)
        def J(u):
            idx=np.clip(np.floor(u*n).astype(int),0,n)
            return z[np.arange(n)[None,:],idx]+M*np.maximum(u-1,0)
        return np.maximum(J(H)-J(L),0)/(2*mu)
    χ=np.tile(p,(n,1))+.08*(1-r)*(1-a)
    H=1.5*a-.0345
    if tight:H=np.where(a>=.75,1.5*a+.444,H)
    H=np.minimum(H,np.minimum(1.886,W))
    φ=I(χ,W-1,H)
    H=1.5*a-.03975-.75*shift
    if tight:H=np.where(a>=.75+shift/2,1.5*a+.3775-.75*shift,H)
    H=np.minimum(H,np.minimum(1.886,W))
    η=I(φ,W-1,H)
    k=np.arange(int(.17*n))/n-.17
    lower=np.maximum(.16,shift/2)
    H=np.minimum(1,np.minimum(.4505,.2905+shift/2)+1.5*y)
    σ=I(η,np.full((1,n),lower),H[None,:])[0]
    S=np.concatenate([[0],σ.cumsum()/n])
    width=(.51-b)+1.5*k
    Mneg=np.maximum(0,np.interp(width,np.arange(n+1)/n,S)-S[int(.16*n)])/(2*mu)**2
    return Mneg.sum()/n
if __name__=='__main__':
 for s in [0,.1,.2,.3,.32]:print(s,gain(500,s,False),gain(500,s,True))
