"""Finite uniform residue lift search, no proof status."""
from scipy.optimize import milp,LinearConstraint,Bounds
from scipy.sparse import coo_matrix
import numpy as np
from itertools import product,combinations
from math import gcd
import warnings
warnings.filterwarnings('ignore',message='Unrecognized options detected')


def clauses(p,q,M):
    sets=set()
    for x in range(M+1):
        for y in range(x+q,M+1,q):
            if 2*y-x<=M:
                sets.add((x,y,2*y-x))
    for x in range(M+1):
        for y in range(M+1):
            for t in range(-2*M//p,2*M//p+1):
                if abs(t)<5:continue
                z=2*y-x+p*t
                if x<=z<=M:
                    sets.add(tuple(sorted({x,y,z})))
    return sorted(sets)


def search(p,q,M,timelimit=.25):
    sets=clauses(p,q,M)
    row=[];col=[];b=[]
    for t in sets:
        row.extend([len(b)]*len(t));col.extend(t);b.append(len(t)-1)
    A=coo_matrix((np.ones(len(col)),(row,col)),shape=(len(b),M+1)).tocsc()
    lo=np.zeros(M+1);lo[0]=1
    sol=milp(-np.ones(M+1),integrality=np.ones(M+1),
        bounds=Bounds(lo,np.ones(M+1)),
        constraints=LinearConstraint(A,-np.inf,b),
        options={'time_limit':timelimit,'threads':1})
    if sol.x is None: return None,None,sol.status
    U=tuple(i for i,y in enumerate(sol.x) if y>.5)
    assert not any(all(x in U for x in t) for t in sets)
    return len(U),U,sol.status


def baseline(p,q):
    r=[0,1,2,2,3,4,4,4,4,5,5,6,6,7,8,8,8]
    n=(5*p+1)//2
    t,v=divmod(n,q)
    return r[t]*q+v*(r[t+1]-r[t])


if __name__=='__main__':
    for p in range(1,16):
        for q in range(1,2*p+2):
            if 5*p>26*q or gcd(p,q)>1:continue
            b=baseline(p,q)
            if b>=(5*p+1)//2:continue
            g,U,s=search(p,q,3*p,.3)
            if g and g>b:
                print(p,q,b,g,s,U,flush=True)

