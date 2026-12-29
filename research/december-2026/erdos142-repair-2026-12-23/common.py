"""Exact common deletion search for selected small examples."""
from objective import terms
from catalog import bits
from collections import Counter
from itertools import combinations
from fractions import Fraction as F
from decimal import Decimal as Dec
from cases import endpoints, data
def run(n,B,v):
    E,G=terms(n,B);s=len(E);V=tuple(bits(B));D=2*v.denominator;fee=D*v
    assert fee.denominator==1;fee=int(fee)
    def vec(z):return tuple(fee*z.bit_count()-D*sum(bool(x&z) for x in E)+D//2*sum(not x&z for x in G[t]) for t in range(1,n))
    levels=sorted(range(1,n),key=lambda t:-len(G[t]))
    lo,hi=0,int(Dec(2).ln()*D*s)
    best=[max(vec(0)),0]
    deg=Counter()
    WE=[Counter({x:D for x in E}) for t in range(n)]
    for e in E:deg.update(bits(e))
    for t in range(1,n):
        for g in G[t]:WE[t][g]+=D//2
    solutions={};num=Counter()
    def walk(z,c,start):
        num['nodes']+=1
        assert c==fee*z.bit_count()-D*sum(bool(x&z) for x in E)
        # For each constraint the total further improvement cannot exceed
        # the sum of positive full marginal savings on the available sites.
        avail=V[start:]
        top=0;fail=0
        for t in levels:
            H=[x for x in G[t] if not x&z]
            value=c+len(H)*(D//2)
            top=max(top,value)
            if value>hi:fail|=1<<t
            if value>=best[0]:
                gain=sum(max(0,sum(w for x,w in WE[t].items() if x>>i&1 and not x&z)-fee) for i in avail)
                if value-gain>=best[0]:
                    num['cut']+=1
                    return
        if top<best[0]:
            best[:]=[top,z]
        for j,i in enumerate(avail):
            ncost=c+fee-D*sum(bool(x>>i&1) and not x&z for x in E)
            if ncost<best[0]:walk(z|1<<i,ncost,start+j+1)
    walk(0,0,0)
    z=best[1]
    print('common',n,B,v,s,'threshold x',D,'=',hi,'best',best[0],list(bits(z)),'sites',sorted([(t,a) for t,a in enumerate(vec(z),1) if a>=hi or a==best[0]]),num,flush=True)
if __name__=='__main__':
    for n,B in [(49,555244782352511),(50,1110498154379391)]:
        v=endpoints(data(3)[n],B.bit_count())[1]
        run(n,B,v)
