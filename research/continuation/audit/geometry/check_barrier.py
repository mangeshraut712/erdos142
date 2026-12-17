"""Exact finite checks of the box first-moment obstruction.

The Haar probability lower bound and neighborhood argument are analytic.
Integer and rational computations here test the identities used in them.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, prod
import json

stat=Counter()

def determinant(A):
    n=len(A)
    x=[list(row) for row in A]
    last=sign=1
    for i in range(n):
        j=next((j for j in range(i,n) if x[j][i]),None)
        if j is None:
            return 0
        if j!=i:
            x[i],x[j]=x[j],x[i]
            sign*=-1
        b=x[i][i]
        for k in range(i+1,n):
            for l in range(i+1,n):
                y=x[k][l]*b-x[k][i]*x[i][l]
                assert y%last==0
                x[k][l]=y//last
            x[k][i]=0
        last=b
    return sign*last

def recorded(vals,q):
    return tuple(int((x%1)*q) for x in vals)

def periodic(q,D):
    # Enumerate all normalized solutions by the equations for Delta_q.
    def find(a):
        j=D-len(a)
        if not j:
            yield a
            return
        excess=sum((c*comb(q,i-j+1) for i,c in enumerate(a,start=j+1)),F(0))
        for b in range(q):
            yield from find([((b-excess)/q)%1,*a])
    Q=2**(D+1)
    rows=set()
    hits=Counter()
    for a in find([]):
        v=[sum((comb(t,j)*c for j,c in enumerate(a,start=1)),F(0))%1
           for t in range(2*q+D+2)]
        assert v[q:]==v[:-q]
        row=recorded(v[:q],Q)
        assert row[0]==0 and row not in rows
        rows.add(row)
        for t in range(q):
            for u in range(t):
                hits[t,u]+=int(row[t]==row[u])
    assert len(rows)==q**D
    assert 4*max(hits.values())<=3*len(rows)
    stat['distinct_periodic_words']+=len(rows)
    stat['pair_collision_bounds']+=len(hits)

def carry(D,m,k):
    Q=2**(D+1)
    groups={}
    for a in product(range(m),repeat=D+1):
        v=[sum(c*comb(t,j) for j,c in enumerate(a))%m for t in range(k)]
        row=tuple(x*Q//m for x in v)
        if row in groups:
            h=[x-y for x,y in zip(groups[row],v)]
            assert all(abs(x)*Q<m for x in h)
            for _ in range(D+1):
                h=[x-y for x,y in zip(h[1:],h)]
            assert not any(h)
            stat['common_record_differences']+=1
        else:
            groups[row]=v
    stat['finite_recordings']+=len(groups)

def pushforward(p,k,folds):
    # Uniform affine progression on p shifted rational grid points.
    # The matrices use integer common denominators p*R or (p*R)^2.
    R=2*max(folds)+1
    q=R*p
    def values(a,b,e):
        return [((m*((a*t+b)%p*R+1))%q)**e*(2*m if e==1 else 1)
                for t in range(k) for m in folds]
    for e in (1,2):
        s=k*len(folds)
        V=[values(a,b,e) for a in range(p) for b in range(p)]
        S=list(map(sum,zip(*V)))
        gram=[[0]*s for _ in range(s)]
        for y in V:
            for i in range(s):
                for j in range(i+1):
                    gram[i][j]+=y[i]*y[j]
        for i in range(s):
            for j in range(i+1):
                u=gram[i][j]*p*p-S[i]*S[j]
                if i//len(folds)!=j//len(folds):
                    assert u==0
                    stat['cross_covariances']+=1
                gram[i][j]=gram[j][i]=u
        assert determinant(gram)>0
        stat['positive_covariances']+=1
        stat['tested_vectors']+=len(V)
    for m in folds:
        for D in range(1,(k+1)//2):
            x=[(F(1,2)+F(t,2*D+1))/m for t in range(D+2)]
            f=[(m*y)%1 for y in x]
            for _ in range(D+1):
                f=[v-u for u,v in zip(f,f[1:])]
            assert f==[-1]
            stat['fold_failures']+=1

def stage():
    for k in range(3,8193):
        n=(k-1).bit_length()
        assert 2**(n-1)<k<=2**n
        prod_lower=1
        prod_period=1
        for j in range(n-1):
            D=2**j
            l=(k-1)//D
            assert l>=2**(n-1-j) and k>2*D
            prod_lower*=n-1-j
            if j<n-2:
                q=(k+4*D-1)//(4*D)
                assert k-q>=D and q>=max(2,2**(n-3-j))
                assert 4*D*(q-1)<k<=4*D*q
                v=max(1,n-3-j)
                assert 4*D*v<=k
                prod_period*=v
            stat['stage_pairs']+=1
        assert prod_lower==factorial(n-1)
        if n>=3:
            assert prod_period==factorial(n-3)
        assert 2**(n-1)*prod(4**j for j in range(n-1))==2**((n-1)**2)

def arbitrary_cells():
    # Replace the nearest node by a possibly cheaper cell time.
    for D in range(1,24):
        for k in range(2*D+1,161,5):
            l=(k-1)//D
            grid=[i*l for i in range(D+1)]
            for t in range(k):
                a=min(grid,key=lambda x:abs(t-x))
                prod0=prod(abs(a-b) for b in grid if b!=a)
                prod1=prod(abs(t-b) for b in grid if b!=a)
                assert prod0<=prod1*2**D
                stat['nearest_replacements']+=1
    # Integer lifts in skew parallelograms with a common convex
    # difference set. The shear is a unimodular change of coordinates.
    for u in range(2,70):
        for D in range(1,6):
            b=(u+2**D-1)//2**D
            assert 3*b<=2*u
            r=(u-1)//2**(D+1)
            for h in [1,13,197]:
                Z=[(x-h*y,y) for x in range(-r,r+1) for y in range(-r,r+1)]
                assert len(set((x%b,y%b) for x,y in Z))==len(Z)<=b*b
                stat['skew_grid_lifts']+=len(Z)
    weights=[0,3,6,8,10,13]
    p=weights[-1]
    cell={i:j for j,(x,y) in enumerate(zip(weights,weights[1:])) for i in range(x,y)}
    old={}
    for a,b,c,d in product(range(p),repeat=4):
        coords=[((a+b*t+7*(c+d*t))%p,(c+d*t)%p) for t in range(4)]
        labels=tuple((cell[x],cell[y]) for x,y in coords)
        if labels in old:
            D=[(x-u-7*(y-v),y-v) for (x,y),(u,v) in zip(coords,old[labels])]
            for u,v,w in zip(D,D[1:],D[2:]):
                assert all(x+z==2*y for x,y,z in zip(u,v,w))
            stat['irregular_cell_lifts']+=1
        else:
            old[labels]=coords
    assert stat['irregular_cell_lifts']

def main():
    for D in range(1,19):
        for l in [1,2,3,5,9,11,37,300]:
            A=[[comb(i*l,j) for j in range(D+1)] for i in range(D+1)]
            assert determinant(A)==l**comb(D+1,2)
            stat['vandermonde_determinants']+=1
    for q in range(2,10):
        for D in range(1,6):
            if q**D<5500:
                periodic(q,D)
    for D,m in [(1,19),(2,11),(3,9)]:
        carry(D,m,2*D+2)
    for p,k,folds in [(11,5,[1,2,3]),(17,8,[1,2,3,4]),
                      (23,9,[1,3,5,7]),(29,11,[1,2,5,8,9])]:
        pushforward(p,k,folds)
    stage()
    arbitrary_cells()
    print(json.dumps(dict(stat),indent=2,sort_keys=True))
if __name__=='__main__':
    main()
