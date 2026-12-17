from itertools import combinations, permutations
from fractions import Fraction as F
from scipy.optimize import linprog
from collections import Counter
import numpy as np


def add(r,v,p=1009):
    a=list(v)
    for y in r:
        j=y.index(1)
        if a[j]: a=[(u-a[j]*w)%p for u,w in zip(a,y)]
    if not any(a): return r
    j=next(i for i,x in enumerate(a) if x)
    b=pow(a[j],-1,p)
    a=tuple((u*b)%p for u in a)
    return tuple(sorted([a]+[tuple((u-y[j]*w)%p for u,w in zip(y,a)) for y in r],reverse=True))


def rref(R):
    h=()
    for v in R: h=add(h,v)
    return h


def allproj(n=5, extras=False):
    masks=[(m//2,)+tuple(int(i in A) for i in range(n)) for m in (1,3) for A in combinations(range(n),m)]
    masks+=[(1,)+tuple(int(i in A) for i in range(n)) for m in (1,2) for A in combinations(range(n),m)]
    allones=(1,)+(0,)*n
    full=rref([tuple(int(i==j) for i in range(n+1)) for j in range(n+1)])
    rep={():0,full:1}
    orbit={():0,full:1}
    def group(v):
        if v in orbit: return orbit[v]
        if add(v,allones)==v: return 1
        j=len(rep)
        rep[v]=j
        for p in permutations(range(1,n+1)):
            w=rref([(row[0],)+tuple(row[i] for i in p) for row in v])
            orbit[w]=j
        return j
    keys=set()
    names=[]
    constraints=[]
    def row(a,b,c,d,typ):
        diff=Counter([a,b])
        diff.subtract([c,d])
        key=tuple(sorted((m,v) for m,v in diff.items() if v and m!=0))
        if not key or key in keys:return
        keys.add(key)
        constraints.append(key)
        names.append((a,b,c,d,typ))
    j=0
    while j<len(rep):
        v=list(rep)[j]
        vals=[add(v,x) for x in masks]
        classes=[group(w) for w in vals]
        for x in classes:row(j,0,x,0,'mono')
        row(j,0,1,0,'bound')
        for (k,x),(l,y) in combinations(enumerate(vals),2):
            if classes[k]==1 or classes[l]==1:continue
            row(j,group(add(x,masks[l])),classes[k],classes[l],(j,k,l))
        j+=1
    print('vars',len(rep),'rows',len(constraints))
    import scipy.sparse as sparse
    rr=[];cc=[];dd=[]
    b=np.zeros(len(constraints)+2)
    for i,r in enumerate(constraints):
        for j,v in r:rr.append(i);cc.append(j);dd.append(v)
    for i in (0,1):
        j=group((masks[i*n],)); rr.append(len(b)-1-i);cc.append(j);dd.append(1);b[-1-i]=(1.,1.5)[i]
    A=sparse.csr_matrix((dd,(rr,cc)),shape=(len(b),len(rep)))
    c=np.zeros(len(rep));c[1]=-1.
    out=linprog(c,A,b,method='highs')
    print(out.fun)
    for i,v in enumerate(rep):print(i,F(out.x[i]).limit_denominator(10**5),v)
    print('dual')
    for i,z in enumerate(out.ineqlin.marginals):
        if z<-1e-6: print(F(-z).limit_denominator(10**5),names[i] if i<len(names) else ('size',2*(len(b)-i)-1),dict(constraints[i]) if i<len(names) else None)
    print('masks',masks)
    return out

if __name__=='__main__':
    allproj()

