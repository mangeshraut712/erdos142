"""Exact rational frontier audit. All cardinality labels are checked against
their occupied masks. Tables at short lengths are independently minimized.
For longer lengths global minimality is conditional on the supplied searches.
"""
from fractions import Fraction as F
from math import isqrt
from collections import Counter
from functools import lru_cache
from pathlib import Path
import sys
C=Counter()
best={}
def record(tag,value,*case):
    if tag not in best or value>best[tag][0]: best[tag]=(value,case)
def primes(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,isqrt(p)+1))]
def steps(n,k,X):
    a=[0]
    for s in range(1,(n-1)//(k-1)+1):
        u=X
        for j in range(1,k): u&=X>>(s*j)
        a.append(u.bit_count())
    return a
def hull(g):
    H=[]
    for j,e in enumerate(g):
        if e==0: H=[(j,e)];continue
        while len(H)>=2:
            a,b=H[-2];u,v=H[-1]
            if (v-b)*(j-u)<(e-v)*(u-a):break
            H.pop()
        H.append((j,e))
    return H
def joins(h):
    return [F(f-e,j-i) for (i,e),(j,f) in zip(h,h[1:])]
def value(h,v):
    return max(j-e/v for j,e in h)
def inverse(h,z):
    return max((j-z)/e for j,e in h if e)
@lru_cache(None)
def row(n,p):
    u,b=divmod(n,p)
    g=[0]
    for i in range(p):
        a=G[u+(i<b)]; new=[10**8]*(len(g)+len(a)-1)
        for j,e in enumerate(g):
            for l,f in enumerate(a):
                if new[j+l]>e+f:new[j+l]=e+f
        g=new
    return hull(g)
def reduced_cost(h,y,P):
    # direct mixing along a lower hull, plus truncation at slope P
    vals=[e+P*max(F(0),y-j) for j,e in h]
    for (i,e),(j,f) in zip(h,h[1:]):
        if i<=y<=j: vals.append(e+(y-i)*F(f-e,j-i))
    return min(vals)
def theta(full,rh,Z,c):
    if Z<=rh[0][0]:return F(0)
    # Compare all common inverse breakpoints, including the capped endpoint
    z={F(rh[0][0]),Z}
    for T,shift in ((full,c),(rh,F(0))):
        for v in joins(T):
            b=value(T,v)-shift
            if rh[0][0]<=b<=Z:z.add(b)
    return max(inverse(full,y+c)/inverse(rh,y) for y in z)
def gap(full,rh,H,t):
    # On every row segment the difference is convex in reciprocal price.
    return max([F(0)]+[value(full,v)-value(rh,v/t)
          for v in [F(1),H]+[w*t for w in joins(rh)] if 1<=v<=H])
def run_budget(n,k,X,p):
    a=steps(n,k,X);e=sum(a);ep=sum(a[p::p])
    # unit step maximal runs, uncovered edges as their own runs
    b=list(map(len,filter(bool,bin(X)[2:].split('0'))))
    run=[0]+[sum(max(0,l-(k-1)*i) for l in b) for i in range(1,len(a))]
    assert all(x<=y for x,y in zip(run,a))
    cost=ep-sum(run[p::p])
    assert p*ep<=e+(p-1)*cost
    C['strict_run_savings']+=cost<ep
    return ep,cost
def analyze(n,k,H,actual):
    full=hull(G[n]);U=value(full,H);r=full[0][0];Delta=U-r
    if Delta<=0:return
    C['profiles']+=1
    V=[F(1)]+[v for v in joins(full) if 1<v<H]+[H]
    # At ties choose the active line in the interior of each segment.
    seg=[]
    for left,right in zip(V,V[1:]):
        x=F(1,2)*(1/left+1/right)
        j,e=max(full,key=lambda a:a[0]-a[1]*x)
        assert j-e/left==value(full,left) and j-e/right==value(full,right)
        X=M[n][j]
        if e:
            deg=max(e-sum(steps(n,k,X^(1<<i))) for i in range(n) if X>>i&1)
            assert deg<=left
            C['active_nonfree']+=1
        seg.append((left,right,j,e,1/left-1/right))
    assert sum(e*w for a,b,j,e,w in seg)==Delta
    dH=seg[-1][3]/H
    dmax=max(e/a for a,b,j,e,w in seg)
    assert 0<dH<=dmax<=U/(k-1)
    ps=primes(n);lam={p:(p**128-1).bit_length() for p in ps}
    bmax=max(sum(lam[p] for p in ps if d%p==0) for d in range(1,1+(n-1)//(k-1)))
    bA=bB=F(0)
    costs={}
    for p in ps:
        A=R=F(0)
        for a,b,j,e,w in seg:
            ep,bad=run_budget(n,k,M[n][j],p)
            A+=ep*w;R+=bad*w
        B=ep/H
        bA+=lam[p]*A;bB+=lam[p]*B
        costs[p]=(A,B,R)
    assert bA<=bmax*Delta and bB<=bmax*dH
    if not bmax: assert len(full)==2
    for eta in [F(1,5),F(1,2),F(4,5)]:
        c=eta*Delta
        T={}
        for p in ps:
            rh=row(n,p);A,B,R=costs[p]
            th=theta(full,rh,U-c,c);T[p]=th
            assert 0<=th<=1
            assert (2*c+c*c/dmax)*th<=A+c*B/(dH+c)
            assert 2*c*th<=A+c*max(F(0),1-c/dH)*B/(dH+c)
            aq4=A+min(F(1),3*c/(dH+c))*B
            assert 4*c*th<=aq4
            if th>0:record('AQ4_ratio',4*c*th/aq4,k,n,H,p,eta)
            C['endpoint_needed']+=4*c*th>A
            C['thresholds']+=1
            C['positive']+=th>0
            factors={F(1),F(p),F(2*p),H}
            if th:
                assert gap(full,rh,H,1/th)==c
                factors|={1/th,1/th+F(1,3)}
            for t in sorted(factors):
                d=gap(full,rh,H,t)
                assert (d>c)==(t*th>1)
                # equation (193)
                witness=any(t*reduced_cost(rh,j-c,H/t)>e for a,b,j,e,w in seg)
                assert witness==(d>c)
                # equation (183)
                alpha=1-t/p; slope=F(k-1)/U
                phi=(max(0,alpha+slope*d)**2-max(0,alpha)**2)/(2*slope)
                assert phi<=t*(1-F(1,p))*R
                C['gap_tests']+=1;C['strict_witnesses']+=witness
                C['positive_phi']+=phi>0
                if phi>0:record('AO_ratio',phi/(t*(1-F(1,p))*R),k,n,H,p,t)
            if th>0:
                record('AQ_ratio',(2*c+c*c/dmax)*th/(A+c*B/(dH+c)),k,n,H,p,eta)
        total=sum(lam[p]*T[p] for p in ps)
        assert total<=(bA+c*bB/(dH+c))/(2*c+c*c/dmax)
        assert total<=bmax/eta*(1+eta*dH/(dH+c))/(2+c/dmax)
        # threshold ties are approached from the strict side
        top=max([F(0)]+[x*sum(lam[q] for q in ps if T[q]>=x) for x in set(T.values())])
        if bmax:
            assert top<=total
            record('weighted_max_actual' if actual else 'weighted_max_other',eta*top/bmax,k,n,H,eta)
            record('total_threshold',eta*total/bmax,k,n,H,eta)
        C['aggregate']+=1
for k in range(3,8):
    row.cache_clear()
    G=[[]];M=[[]]
    sources=[Path('base'+str(k))]
    if '--extended' in sys.argv and k in (3,4):sources.append(Path('additional'+str(k)))
    for path in sources:
        for line in path.read_text().splitlines():
            kk,n,j,e,X=map(int,line.split())
            if n==len(G):G.append([]);M.append([])
            assert kk==k and n==len(G)-1 and j==len(G[n])
            assert X.bit_count()==j and X>>n==0
            a=steps(n,k,X)
            assert sum(a)==e
            for s,b in enumerate(a[1:],1):
                assert (j-b)*(2*e+j)>=j*j
                for r in range(1,len(a)//s+1):
                    assert (a[r*s] if r*s<len(a) else 0)>=j-r*(j-b)
            C['masks']+=1
            G[n].append(e);M[n].append(X)
    for n in range(k,len(G)):
        assert len(G[n])==n+1
        if n<=16:
            small=[10**8]*(n+1)
            edges=[sum(1<<(a+i*d) for i in range(k)) for d in range(1,n) for a in range(n-(k-1)*d)]
            for x in range(1<<n):
                j=x.bit_count();small[j]=min(small[j],sum((x&f)==f for f in edges))
            assert small==G[n]
            C['independent_subsets']+=1<<n
        actual=F((2**k)*((2*n-1).bit_length())**(4*(k-1)))
        for price in [F(3),F(10),F(n),actual]:
            analyze(n,k,price,price==actual)
    print('arity',k,'through',len(G)-1,flush=True)
print(dict(C))
for tag,(x,case) in best.items():print(tag,float(x),x,case)
