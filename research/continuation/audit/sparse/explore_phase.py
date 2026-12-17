"""Search for small residue-dependent free alphabets; a proposal requires proof."""
import numpy as np
from itertools import product,combinations
from scipy.optimize import LinearConstraint, Bounds, milp
from scipy.sparse import coo_matrix
from fractions import Fraction


def rows(p,width=4,guard=4,continuous=False):
    clauses=set()
    for a in range(p):
        for x,y in combinations(range(width),2):
            if 2*y-x<width:
                clauses.add(tuple(a*width+z for z in (x,y,2*y-x)))
    for x,y,z in product(range(width),repeat=3):
        if x>z: continue
        q=x-2*y+z
        if abs(q)<=guard: continue
        for a,b in product(range(p),repeat=2):
            for carry in ((-1,0,1) if continuous else (0,)):
                c=(2*b-a-q+carry)%p
                clauses.add(tuple(sorted({a*width+x,b*width+y,c*width+z})))
    return sorted(clauses)


def solve(p,width=4,guard=4,continuous=False,timelimit=5):
    clauses=rows(p,width,guard,continuous)
    if width==4:
        clauses.extend([(j,) for j in ()])
    n=p*width
    r=[];c=[];b=[]
    for cl in clauses:
        r.extend([len(b)]*len(cl));c.extend(cl);b.append(len(cl)-1)
    val=np.ones(len(r))
    A=coo_matrix((val,(r,c)),shape=(len(b),n)).tocsc()
    lower=np.zeros(n)
    if width==4:
        lower[[0,1,3]]=1
    res=milp(-np.ones(n),integrality=np.ones(n),
        bounds=Bounds(lower,np.ones(n)),
        constraints=LinearConstraint(A,-np.inf,b),
        options={'time_limit':timelimit,'threads':1})
    sol=None
    if res.x is not None:
        sol=[tuple(i for i in range(width) if res.x[a*width+i]>.5) for a in range(p)]
    return res.status,(-res.fun if res.fun is not None else None),sol

