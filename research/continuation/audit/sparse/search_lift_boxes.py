"""Private exploratory finite LP on lifted unit boxes; no theorem from floats."""
import itertools as it
from functools import lru_cache
from scipy.optimize import linprog
import numpy as np

def parity(a):return tuple(t%2 for t in a)

@lru_cache(None)
def vertices(a,b,r):
    lo=r
    hi=100-r
    out=set()
    for k in range(-1,5):
        m=2*(100*k+lo)-100*(a+b)
        n=2*(100*k+hi)-100*(a+b)
        pts=[(x,y) for x in (lo,hi) for y in (lo,hi)]
        pts+=[(x,s-x) for x in (lo,hi) for s in (m,n)]
        pts+=[(s-y,y) for y in (lo,hi) for s in (m,n)]
        for x,y in pts:
            if lo<=x<=hi and lo<=y<=hi and m<=x+y<=n:
                out.add((x,y,k%2,100*(a+b)+x+y-200*k))
    return tuple(out)

def idx(a):return sum(i<<j for j,i in enumerate(a))

@lru_cache(None)
def rows(a,b,r):
    d=len(a);j=d+1
    k=j*idx(parity(a));l=j*idx(parity(b))
    out=[]
    for coords in it.product(*(vertices(u,v,r) for u,v in zip(a,b))):
        x,y,c,z=zip(*coords)
        m=j*idx(c)
        row=[0]*(j*2**d)
        row[k]+=100;row[l]+=100;row[m]-=200
        for i in range(d):
            row[k+1+i]+=x[i];row[l+1+i]+=y[i];row[m+1+i]-=z[i]
        out.append((c,row))
    return tuple(out)

def run(S,r=1,debug=False):
    P={parity(a) for a in S}
    V=[v for a,b in it.combinations(S,2) for c,v in rows(a,b,r) if c in P]
    if not V:return True
    M=np.array(V)
    d=M.shape[1]
    res=linprog(np.zeros(d),A_ub=-M,b_ub=-np.ones(len(V)),bounds=[(None,None)]*d,
                 method='highs',options={'presolve':True})
    if debug:print(res.status,res.message,res.x)
    if res.status==0:return res.x.tolist()
    return None

def full(d,r=1,limit=4):
    out=[]
    E=list(it.product(range(2),repeat=d))
    alph=[[tuple(2*v+u for u,v in zip(a,b)) for b in E] for a in E]
    count=0
    for p in range(1,d+1):
        seed=[tuple(0 for i in range(d)),tuple(2*int(i<p) for i in range(d))]
        for vals in it.product(*alph[1:]):
            S=seed+list(vals)
            count+=1
            z=run(S,r)
            if z:
                out.append((S,z))
                if len(out)>=limit:break
        if len(out)>=limit:break
    return count,out

