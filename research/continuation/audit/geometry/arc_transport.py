"""Exploratory finite cyclic marginals under one defect."""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix


def maxmass(q, A, u, target=None):
    A = list(A)
    m = len(A)
    lookup = {x:i for i,x in enumerate(A)}
    r,c,v=[],[],[]
    j = 0
    for iy,y in enumerate(A):
        for ix,x in enumerate(A):
            z = (u+2*y-x)%q
            if z not in lookup or ix > lookup[z]:
                continue
            r.extend([ix,lookup[z],iy+m])
            c.extend([j]*3)
            v.extend([.5,.5,1])
            j += 1
    if not j:return 0.
    M=coo_matrix((v,(r,c)),shape=(2*m,j)).tocsc()
    if target is None: target = [1/m]*m
    result=linprog(-np.ones(j), A_ub=M, b_ub=target+target, method='highs')
    if not result.success: raise ArithmeticError(result.message)
    return -result.fun

if __name__=='__main__':
    for q in [31,37,41,43,53,61]:
        for m in [(q+1)//2,round(.56*q),round(.65*q)]:
            values=[maxmass(q,range(m),u) for u in range(q//2+1)]
            print(q,m,'minimum',round(min(values),7),'u',int(np.argmin(values)),'first',*[round(v,4) for v in values[:12]])
