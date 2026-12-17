"""Exact small-model tests for two_errors.tex, using zero-based intervals."""
from collections import Counter
from itertools import combinations, product
from math import gcd
import json


def fp(X):
    return all(2*y-x not in X for x,y in combinations(sorted(X),2))


def admissible(X,d):
    return all(not (abs(x-2*y+z)<=2*d and (x-2*y+z)%d==0)
               for x,z in combinations(X,2) for y in X if y not in (x,z))


def centers(C,d):
    return all(not (abs(x-2*y+z)<=4*d and (x-2*y+z)%d==0)
               for x,z,y in product(C,repeat=3) if x!=y or y!=z)


def augment(X,d,out):
    C={x for x in X if x+d in X}
    S=X-C-{x+d for x in C}
    assert 2*len(C)+len(S)==len(X) and centers(C,d)
    T={x for x in S if x+2*d not in X and (d%2 or x+d//2 not in X)}
    assert len(T)*4>=len(S)
    assert fp(X|{x+d for x in T}) and all(x+d not in X for x in T)
    for x in S:
        nb={y for y in X if 2*abs(y-x) in (d,4*d)}
        assert nb<=S
        assert len({y for y in nb if y>x})<=1
        assert len({y for y in nb if y<x})<=1
    out['sparse_sets']+=1
    out['center_words']+=len(C)**3
    out['tight_paths']+=int(S and 4*len(T)==len(S) or 0)


def test_centers(C,d,out):
    pair={x+i*d for x in C for i in range(2)}
    triple={x+i*d for x in C for i in range(3)}
    assert len(pair)==2*len(C) and admissible(pair,d)
    assert len(triple)==3*len(C)
    assert {(x,y,2*y-x) for x,y in combinations(sorted(triple),2) if 2*y-x in triple}=={
                    (x,x+d,x+2*d) for x in C}
    for p,q in ((4,5),(2,1),(1,1),(7,3)):
        den=2*q; tot=0
        for b in range(den*d):
            A={}
            for x in C:
                start=2*p*x+b
                lo=x+d*((start-den*x+den*d-1)//(den*d))
                assert start<=den*lo<start+den*d
                while den*lo<start+5*p*d:
                    assert lo not in A
                    A[lo]=x
                    lo+=d
            for x,y in combinations(sorted(A),2):
                if 2*y-x in A:
                    assert A[x]==A[y]==A[2*y-x]
            if (p,q)==(4,5):
                assert len(A)==2*len(C) and fp(A)
            if (p,q)==(2,1):
                assert len(A)==5*len(C)
                assert fp({x for x in A if x-2*d not in A or x+2*d not in A})
            tot+=len(A)
            out['scalings']+=1
        assert tot==5*p*d*len(C)
    for p,q,U in ((1,2,(0,1,2)),(1,3,(0,1,2)),(3,4,tuple(range(8)))):
        if gcd(d,p*q)>1:continue
        tot=0
        for b in range(q):
            Y=[(p*x+d*u+b)//q for u in U for x in C if (p*x+d*u+b)%q==0]
            assert len(Y)==len(set(Y)) and fp(Y)
            tot+=len(Y)
            out['rational_phases']+=1
        assert tot==len(U)*len(C)
    out['center_sets']+=1


def uniform_barrier(out):
    n=13
    for p in range(1,7):
        for mask in range(1<<n):
            U=tuple(i for i in range(n) if mask>>i&1)
            # Test the hypothesis by residue and extrema, all repetitions allowed.
            lo={x%p:min(v for v in U if v%p==x%p) for x in U}
            hi={x%p:max(v for v in U if v%p==x%p) for x in U}
            good=all(max(hi[i]+hi[z]-2*lo[j],2*hi[j]-lo[i]-lo[z])<=4*p
                     for i in lo for j in lo for z in [(2*j-i)%p] if z in lo)
            if not good:continue
            out['uniform_alphabets']+=1
            assert len(U)<=(5*p+1)//2
            if len(U)>2*p:
                assert max(U)-min(U)<3*p
            for q in range(p,n//2+1):
                if all(fp({x for x in U if x%q==r}) for r in range(q)):
                    assert len(U)<=2*q
                    out['uniform_tests']+=1


def span(out):
    # Rational 1/2 grid. Each local width is forced ≤2.
    sets=[()] + [S for k in range(1,4) for S in combinations(range(9),k)
                 if S[-1]-S[0]<=4 and all(t-s>=2 for s,t in zip(S,S[1:]))]
    for m in range(1,5):
        for V in product(sets,repeat=m):
            if sum(map(len,V))<=2*m:continue
            if all(V[i][-1]+V[z][-1]-2*V[j][0]<=8
                   and 2*V[j][-1]-V[i][0]-V[z][0]<=8
                   for i in range(m) for j in range(m) for z in [(2*j-i)%m]
                   if V[i] and V[j] and V[z]):
                E=[v for S in V for v in S]
                assert max(E)-min(E)<6
                out['span_tests']+=1


def table(out):
    T=((0,1,3),(2,3),(0,1),(3,))
    for d in range(1,25):
        for m in range(1,5*d+1):
            if 5*d%m or 6*d%m==0 or (5*d//m)%2==0:continue
            w=5*d//m
            # Periodic assignment with the exceptional residue set to 0.
            assert all(fp(U) for U in T)
            for rot in range(4):
                U=[T[((a//m)*pow(w,-1,4)+rot)%4] if a%m==0 else (1,2)
                   for a in range(4*m)]
                assert sum(map(len,U))==8*m
                for a in range(4*m):
                    for b in range(4*m):
                        for e in (-6,-5,5,6):
                            c=(2*b-a+e*d)%(4*m)
                            assert all(x-2*y+z!=-e for x in U[a] for y in U[b] for z in U[c])
                        out['balance_configurations']+=4


def main():
    n=13;out=Counter()
    for d in range(1,7):
        for mask in range(1<<n):
            X={x for x in range(n) if mask>>x&1}
            if admissible(X,d):augment(X,d,out)
            if centers(X,d):test_centers(X,d,out)
    assert admissible({0,4,5,9},2) and out['tight_paths']>=1
    uniform_barrier(out)
    span(out)
    table(out)
    print(json.dumps(dict(out),sort_keys=True,indent=2))


if __name__=='__main__':main()

