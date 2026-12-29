"""Independent reconstruction of targets, exact subset DP for small tests, MILP cross checks."""
from collections import Counter,defaultdict
from functools import lru_cache
from itertools import combinations,product
from pathlib import Path
import sys
stats=Counter()
def words(A,N,k,h):
    roles={2*x:x for x in A}
    roles.update({2*x+h:x for x in A if 2*x+h<N})
    W=set()
    for x,z in combinations(sorted(roles),2):
        d,rem=divmod(z-x,k-1)
        if rem or not d%2:continue
        if all(x+i*d in roles for i in range(k)):
            W.add(tuple(roles[x+i*d] for i in range(k)))
    return W
def families(A,n,k,q):
    F=set()
    for t in [1,3,5]:
        for W in words(A,2*n,k,q*t):
            F.add((t,tuple(sorted(set(W)))))
    F=sorted(F)
    return [G for G in ([e for e in F if len({x%q for x in e[1]})==1],
                         [e for e in F if len({x%q for x in e[1]})>1],F,
                         *[[e for e in F if e[0]==t] for t in [1,3,5]])]
def resources(F):
    return [set([('L',h,x) for x in W]+[('P',x,y) for x,y in combinations(W,2)]) for h,W in F]
def dp(F):
    items=resources(F)
    S={r:sum(1<<i for i,f in enumerate(items) if r in f) for r in set().union(*items)}
    @lru_cache(None)
    def price(m):
        if not m:return 0
        i=m.bit_length()-1
        return 1+min(price(m&~S[r]) for r in items[i])
    return price((1<<len(F))-1)
def mip(F):
    import numpy as np
    from scipy.optimize import milp, Bounds, LinearConstraint
    if not F:return 0
    sets=resources(F)
    R=sorted(set().union(*sets))
    A=np.array([[int(r in row) for r in R] for row in sets])
    d=len(R)
    ans=milp(np.ones(d),integrality=np.ones(d),bounds=Bounds(0,1),
             constraints=LinearConstraint(A,1,np.inf),options={'mip_rel_gap':0.0})
    assert ans.success and np.all(A@np.rint(ans.x)>=1)
    assert abs(ans.fun-sum(np.rint(ans.x)))<1e-6
    return round(ans.fun)
def completed(path):
    raw=Path(path).read_text().splitlines()
    bounds={}; cases=[]
    for row in raw:
        if row.startswith('N '):
            _,k,n,g,m=row.split()
            bounds[int(n)]=(int(g),int(m))
    for row in raw:
        if row.startswith('A ') and len(row.split())==13:
            k,n,q,mask,ni,nx,*prices=map(int,row.split()[1:])
            if n in bounds:cases.append((k,n,q,mask,ni,nx,prices))
    return cases,bounds
def main():
    for path in ['triple.log','four.log']:
        cases,bounds=completed(path)
        seen=Counter()
        for k,n,q,mask,ni,nx,prices in cases:
            A=[x for x in range(n) if mask>>x&1]
            assert len(A)==bounds[n][0] and all(any(x+i*d not in A for i in range(2,k))
                     for x in A for y in A if y>x for d in [y-x])
            seen[n]+=1
            F=families(A,n,k,q)
            assert (ni,nx)==tuple(map(len,F[:2]))
            stats['families']+=1
            if len(F[2])<=20:
                assert list(map(dp,F))==prices
                stats['DP comparisons']+=6
            if seen[n]<=2 or (n*7+mask)%71==0:
                assert list(map(mip,F))==prices
                stats['MILP comparisons']+=6
        for n,c in seen.items():assert bounds[n][1]==c
        print(path,max(bounds),len(cases),flush=True)
    print(stats)
if __name__=='__main__':main()
