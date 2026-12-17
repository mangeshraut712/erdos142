"""Exact small models for MIXED_ANCHORS.tex, with no floating point."""
from fractions import Fraction as F
from itertools import product,combinations
from random import Random
from collections import Counter
import json

rng=Random(1421418)


def normalize(row):
    s=sum(row)
    assert s>0
    return [F(v,s) for v in row]


def profile(A,V):
    n=len(A)
    return [sum(p*A[(x+i)%n] for i,p in enumerate(V)) for x in range(n)]


def triple(A,B,C):
    n=len(A)
    return sum(A[x]*B[(x+h)%n]*C[(x+2*h)%n]
               for x,h in product(range(n),repeat=2))/n**2


def discrepancy(P,C):
    n=len(P)
    out=[F(0)]*n
    for y,z in product(range(n),repeat=2):
        out[(2*z-y)%n]+=P[y]*C[z]
    assert sum(out)==1
    return out


def diagonal(A,D,V,Q):
    n=len(A)
    return sum(V[i]*Q[j]*D[(i-j)%n] for i,j in product(range(n),repeat=2))


def best_pair(M):
    a,b=M[0]
    c,d=M[1]
    candidates={F(0),F(1)}
    if a-c!=b-d:
        x=(d-c)/(a-c-b+d)
        if 0<=x<=1:
            candidates.add(x)
    lower=max(min(a*x+c*(1-x),b*x+d*(1-x)) for x in candidates)
    candidates={F(0),F(1)}
    if a-b!=c-d:
        x=(d-b)/(a-b-c+d)
        if 0<=x<=1:
            candidates.add(x)
    upper=min(max(a*x+b*(1-x),c*x+d*(1-x)) for x in candidates)
    assert lower==upper
    # Check also the exact minimum of the quadratic on [0,1].
    candidates={F(0),F(1)}
    if a-b-c+d>0:
        x=(2*d-b-c)/(2*(a-b-c+d))
        if 0<=x<=1:
            candidates.add(x)
    qmin=min(a*x*x+(b+c)*x*(1-x)+d*(1-x)**2 for x in candidates)
    assert qmin<=lower
    return lower


def r3(m):
    for r in reversed(range(m+1)):
        for S in combinations(range(m),r):
            if all(a+c!=2*b for a,b,c in combinations(S,3)):
                return r


def tests():
    cnt=Counter()
    for n,m in ((5,3),(7,5),(11,8)):
        rm=r3(m)
        for j in range(10):
            G=range(n)
            A=[n*v for v in normalize([rng.randrange(1+(j%2),8) for _ in G])]
            if j>3:
                B=set(rng.sample(list(G),n//2+1))
                A=[F(n,len(B)) if x in B else F(0) for x in G]
            pts=[]
            for i in range(2):
                P,C=(normalize([rng.randrange(int(j<4),7) for _ in G]) for _ in range(2))
                pts.append((P,C))
            nu=[discrepancy(P,C) for P,C in pts]
            D=[triple(A,A,A[v:]+A[:v]) for v in G]
            assert sum(D)==n
            M=[[diagonal(A,D,p,q) for q in nu] for p in nu]
            vstar=best_pair(M)
            cnt['games']+=1
            cnt['nonsymmetric']+=int(M[0][1]!=M[1][0])
            for i,(P,C) in enumerate(pts):
                FP,FC=profile(A,P),profile(A,C)
                for r,Q in enumerate(nu):
                    assert M[r][i]==triple(profile(A,Q),FC,FP)
                    cnt['translates']+=1
            for k in range(4):
                weights=F(k,3),F(3-k,3)
                W=[weights[0]*a+weights[1]*b for a,b in zip(*nu)]
                FW=profile(A,W)
                tau=F(1,100 if k<2 else 6)
                passed=weighted=F(0)
                ksq=F(1)
                for i,(P,C) in enumerate(pts):
                    FP,FC=profile(A,P),profile(A,C)
                    for d in G:
                        rows=[P[y]*C[(y+d)%n] for y in G]
                        sd=sum(rows)
                        if not sd:
                            continue
                        B=normalize(rows)
                        Fd=profile(A,B)
                        assert max(B)<=max(P)*max(C)/sd
                        ksq=max(ksq,sum(t*t for t in Fd)/n)
                        cells=[int(min(FW[(w-2*d)%n],FC[(w-d)%n],FP[w])>=tau) for w in G]
                        for w in G:
                            exp=sum(rows[y]*A[(w+y)%n] for y in G)
                            assert exp==sd*Fd[w]
                            if cells[w]:
                                passed+=weights[i]*sd/n
                                weighted+=weights[i]*exp/n
                            cnt['observations']+=1
                        b=F(sum(cells),n)
                        raw=[F(a) for a in cells]
                        assert triple(raw,raw,raw)>=max(0,b-F(rm,m))/m
                        assert triple(FW,FC,FP)>=tau**3*triple(raw,raw,raw)
                        cnt['progression_tests']+=1
                assert weighted>=1-3*tau
                assert weighted**2<=ksq*passed
                p=(1-3*tau)**2/ksq
                assert passed>=p
                A0=tau**3*max(0,p-F(rm,m))/m
                assert diagonal(A,D,W,W)>=A0 and vstar>=A0
                cnt['positive']+=int(A0>0)
                cnt['samples']+=1
    assert cnt['positive'] and cnt['nonsymmetric']
    return cnt


def integer_test():
    cnt=Counter()
    for N,n,R in ((4,17,1),(7,29,2),(8,41,4)):
        assert 2*N+6*R<n
        for j in range(5):
            Y=tuple(rng.sample(range(N),1+j%N))
            integer=Counter(a-2*b+c for a,b,c in product(Y,repeat=3))
            cyclic=Counter((a-2*b+c)%n for a,b,c in product(Y,repeat=3))
            for v in range(-6*R,6*R+1):
                assert integer[v]==cyclic[v%n]
                cnt['shifts']+=1
            cnt['triples']+=len(Y)**3
    return cnt


if __name__=='__main__':
    print(json.dumps({'cyclic':tests(),'integer':integer_test()},indent=2,sort_keys=True))

