import z3 as z
from itertools import combinations,permutations
def split4(p,q,which,a=3,b=4,hole=0.0,gapmin=.0001,order=None,timeout=1000,test='strict'):
    n=p+q
    U=[z.Real('u%d'%i) for i in range(n)]
    V=[z.Real('v%d'%i) for i in range(n)]
    T=[z.Real('t%d'%i) for i in range(n)]
    S=z.Solver()
    S.set(timeout=timeout)
    O=list(range(n)) if order is None else list(order)
    L=[u+t for u,t in zip(U,T)]
    R=[v+t for v,t in zip(V,T)]
    for i in range(n):
        m=0 if i<p else b
        S.add(U[i]>=m,V[i]<=m+a,U[i]+gapmin<=V[i],L[i]>=0,R[i]<=2*b+a)
        if i in [0,p]:S.add(U[i]==m)
        if i in [p-1,n-1]:S.add(V[i]==m+a)
        if i>0 and i!=p:
            if i==which: 
                S.add(V[i-1]>=U[i]+gapmin,U[i]>=U[i-1]+gapmin,V[i]>=V[i-1]+gapmin)
                if i>1 and i-1!=p:S.add(U[i]>=V[i-2])
            else:
                S.add(U[i]==V[i-1])
    for i,j in combinations(O,2):
        S.add(R[i]<=L[j])
        S.add(z.Or(T[i]==T[j],R[i]+V[i]-U[i]<=L[j]))
        S.add(z.Or(T[i]==T[j],R[i]+V[j]-U[j]<=L[j]))
    for i,j,k in combinations(O,3):
        S.add(z.Or(T[i]+T[k]==2*T[j],L[i]+L[k]>=2*R[j],R[i]+R[k]<=2*L[j]))
    if S.check()!=z.sat:
        return None
    m=S.model()
    return [[m[u],m[v],m[t]] for u,v,t in zip(U,V,T)]

def alls(nmax=7,a=3,b=4):
    for n in range(3,nmax+1):
        for p in range(2,n):
            for w in range(1,p):
                r=split4(p,n-p,w,a,b)
                if r: print(n,p,w,r,flush=True)
if __name__=='__main__': alls()
