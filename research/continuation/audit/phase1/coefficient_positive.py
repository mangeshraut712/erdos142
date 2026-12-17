from fractions import Fraction as F
def go(N,s,diag=False):
    G={(1,0):s/2,(1,1):s/2};C={};V={(1,0):(1,0),(1,1):(1,0)}
    def upd(u,v,w=None,z=None):
        L=[u,v] if w is None else [u,v,w,z]
        t=sum(G[x] for x in L)-(0 if w is None else 1)
        if t<G[n,j]:
            G[n,j]=t;C[n,j]=L
            V[n,j]=(sum(V[x][0] for x in L),sum(V[x][1] for x in L)+(0 if w is None else 1))
    def trace(t):
        if t in T:return
        T.add(t)
        for x in C.get(t,[]):trace(x)
        print(t,round(G[t],6),V[t],C.get(t))
    for n in range(2,N+1):
        for j in range(0,n+1):
            G[n,j]=1;V[n,j]=(0,-1)
            for a in range(1,n//2+1):
                b=n-a
                for i in range(max(0,j-b),min(j,a)+1):
                    h=j-i
                    upd((a,i),(b,h))
                    for d in range(1,min(a-i,h)+1):upd((a,i),(b,h),(a,i+d),(b,h-d))
            if G[n,j]<-1e-10:
                if diag:
                    T=set();trace((n,j))
                return n,j,F(2*V[n,j][1],V[n,j][0])
        if diag:print(n, list(map(lambda j:round(G[n,j],6),range(n//2+1))))
    return None
if __name__=='__main__':
    s=F(57,100)
    for k in range(30):
        out=go(36,float(s))
        if out is None:break
        print(s,float(s),out)
        s=out[2]
    print('limit',s,float(s))
    go(20,float(s)-1e-10,True)

