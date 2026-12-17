"""Exhaustive placement checks and the exact arithmetic growth gap."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
import json

def placements(m,p,q):
    return [
        [(0,3*m+q,0),(3*m+p,7*m,4*m)],
        [(0,m+q,0),(m+p,3*m,2*m),(4*m,7*m,4*m)],
        [(0,m,0),(2*m,2*m+q,m),(2*m+p,3*m,2*m),(4*m,7*m,4*m)]]

def valid(m,p,q,out):
    assert 0<p<q<m and q-p<=p and p+2*(q-p)<=m
    for index,A in enumerate(placements(m,p,q)):
        X={}
        source=Counter()
        for u,v,t in A:
            for x in range(u,v):
                y=x+t
                assert 0<=y<11*m and y not in X
                X[y]=x
                source[x]+=1
        bonus=[3,1,2][index]
        for x in range(7*m):
            expected=1+int(bonus*m+p<=x<bonus*m+q)
            if index>=1 and 3*m<=x<4*m:expected-=1
            if index==2 and m<=x<2*m:expected-=1
            assert source[x]==expected
            out['source_multiplicities']+=1
        for a,b in product(X,repeat=2):
            if a>=b: continue
            c=2*b-a
            if c not in X: continue
            assert X[a]+X[c]==2*X[b] and X[a]!=X[b]
            out['all_crossing_lifts' if a-X[a]!=c-X[c] else 'internal_lifts']+=1
        out['placements']+=1

def powers(out):
    for L in range(2,40):
        m=2**L
        spans=[]
        for j in range(2,L+1):
            z=2**(L-j)
            for p,q in [(z,2*z),(m-2*z,m-z)]:
                assert p+2*(q-p)<=m and p>=q-p
                spans.append((p,q))
        A=sorted(spans)
        assert len(A)==2*L-2 and A[0][0]==1 and A[-1][1]==m-1
        assert all(t[1]==u[0] for t,u in zip(A,A[1:]))
        out['dyadic_covers']+=1
    L=24;c=2*L-1
    assert 3**17<11*2**L
    D=(F(1,2)-F(4*c*c+4*c+2,2**17))/((2*c*c-1)*c)
    assert D>F(1,500000)
    assert F(1,500000)-F(1,2**20)>F(1,1000000)
    out['bound_numerator']=D.numerator
    out['bound_denominator']=D.denominator

if __name__=='__main__':
    out=Counter()
    for m in range(3,22):
        for p in range(1,m):
            for q in range(p+1,m):
                if q-p<=p and p+2*(q-p)<=m:
                    valid(m,p,q,out)
    powers(out)
    print(json.dumps(dict(out),sort_keys=True,indent=2))
