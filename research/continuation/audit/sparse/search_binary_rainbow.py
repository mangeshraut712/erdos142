"""Explore periodic relabelings of paired centers at the derivative threshold."""
from collections import Counter
from itertools import product
from functools import lru_cache


def build(q,L,guard=5):
    forbidden=set()
    E={ (sign,j,s):Counter() for sign,j,s in product((-1,1),range(3,guard),range(q))}
    for x,y in product(range(L),repeat=2):
        if abs(x-y)<3:continue
        for r in range(q):
            forbidden.add(tuple(sorted({r*L+x,(r+x-y)%q*L+y})))
    for x,y,z in product(range(L),repeat=3):
        c=2*y-x-z
        if abs(c)<3: continue
        for r,s in product(range(q),repeat=2):
            sites=tuple(sorted({r*L+x, (r+s)%q*L+y,(r+2*s+c)%q*L+z}))
            if abs(c)>=guard: forbidden.add(sites)
            else:E[1 if c>0 else -1,abs(c),s][sites]+=1
    return forbidden,E


def zz(q,L,timeout=5000,guard=5,alpha=(1,0),minimum=0):
    import z3 as z
    bad,E=build(q,L,guard)
    X=[z.Bool('x%d'%i) for i in range(q*L)]
    Z=z.Solver();Z.set(timeout=timeout)
    Z.add([z.Or([z.Not(X[t]) for t in e]) for e in bad])
    def sumrow(j):return z.Sum([z.If(X[j*L+t],1,0) for t in range(L)])
    mx=sumrow(0)
    Z.add([mx>=sumrow(i) for i in range(1,q)])
    Z.add(z.PbGe([(x,1) for x in X],2*q+1))
    Z.add(z.Or([X[i*L] for i in range(q)]))
    Z.add(z.Or([X[i*L+L-1] for i in range(q)]))
    @lru_cache(None)
    def word(e):return z.And([X[t] for t in e])
    maxcost={j:z.Int('cost%d'%j) for j in range(3,guard)}
    for (sg,j,s),terms in E.items():
        if not alpha[j-3]:continue
        Z.add(maxcost[j]>=z.Sum([z.If(word(e),v,0) for e,v in terms.items()]))
    Z.add(2*sum(alpha)*(z.Sum([sumrow(i) for i in range(q)])-2*q)>
          sum(a*(1 if j==3 else 4)*maxcost[j] for j,a in enumerate(alpha,3))+minimum)
    s=Z.check()
    if s!=z.sat:return str(s)
    A=[[j for j in range(L) if z.is_true(Z.model()[X[i*L+j]])] for i in range(q)]
    return ('sat',A,[str(Z.model()[v]) for v in maxcost.values()])

if __name__=='__main__':
    for q in range(2,9):
        for L in range(4,8):
            print(q,L,zz(q,L,timeout=1800),flush=True)
