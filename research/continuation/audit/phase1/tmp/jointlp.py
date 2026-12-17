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



def allproj(n=3):
    masks=[(j,)+tuple(int(i in A) for i in range(n)) for m in range(1,n+1)
            for A in combinations(range(n),m) for j in range(m+1)]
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
            for neg in [False,True]:
                w=rref([(((sum(row[1:])-row[0])%1009 if neg else row[0]),)+tuple(row[i] for i in p) for row in v])
                orbit[w]=j
        return j
    names=[]
    constraints={}
    def row(a,b,c,d,typ):
        diff=Counter([a,b])
        diff.subtract([c,d])
        key=tuple(sorted((m,v) for m,v in diff.items() if v and m!=0))
        if not key or key in constraints:return
        constraints[key]=len(names)
        names.append((a,b,c,d,typ))
    j=0
    while j<len(rep):
        v=list(rep)[j]
        active={i for i in range(1,n+1) if any(row0[i] for row0 in v)}
        miss=set(range(1,n+1))-active
        vals=[add(v,x) for x in masks]
        classes=[group(w) for w in vals]
        for x in classes:row(j,0,x,0,'mono')
        row(j,0,1,0,'bound')
        for (k,x),(l,y) in combinations(enumerate(vals),2):
            if classes[k]==1 or classes[l]==1:continue
            if any(masks[k][i]*masks[l][i] for i in miss):continue
            row(j,group(add(x,masks[l])),classes[k],classes[l],(j,k,l))
        j+=1
    print('vars',len(rep),'rows',len(constraints))
    A=np.zeros((len(constraints),len(rep)))
    b=np.zeros(len(A))
    for i,r in enumerate(constraints):
        for j,v in r:A[i,j]=v
    singleton=group((masks[0],))
    c=np.zeros(len(rep));c[singleton]=1.
    out=linprog(c,A,b,bounds=[(0,0),(1,1)]+[(0,None)]*(len(rep)-2),method='highs')
    print(out.fun,'s=',F(2*out.fun).limit_denominator(10**6))
    for i,v in enumerate(rep):print(i,F(out.x[i]).limit_denominator(10**5),v)
    print('dual')
    for i,z in enumerate(out.ineqlin.marginals):
        if z<-1e-6: print(F(-z).limit_denominator(10**5),names[i],dict(list(constraints)[i]))
    print('masks',masks)
    return out

if __name__=='__main__':
    import sys
    allproj(int(sys.argv[1]))

