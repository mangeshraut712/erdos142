"""Exact finite model checks of the three-magnitude matching proof."""
from collections import Counter
from itertools import combinations,product
from fractions import Fraction as F
from functools import lru_cache
import json


def free(X):
    return all(2*y-x not in X for x,y in combinations(sorted(X),2))


def sparse(X,d):
    for x,z in combinations(X,2):
        for y in X:
            if y in (x,z):continue
            t=abs(x+z-2*y)
            if t<=3*d and not t%d:
                return False
    return True


def pairs(C,d,out):
    H=[]
    for x,y,z in product(C,repeat=3):
        t=abs(x-2*y+z)
        if t<=5*d and not t%d and not (x==y==z):
            assert x==z and t==5*d
            if x<y:
                H.append((x,y))
        out['center_words']+=1
    assert len(set(t for p in H for t in p))==2*len(H)
    out['exceptional_pairs']+=len(H)
    return H


def candidates(a,d,t,q,b):
    # t/q candidates in a residue, interval starting at
    # y=(t/(3q))*a+b/(3q). All boundaries are rational.
    den=3*q
    z=den*d
    start=a+d*((t*a+b-den*a+z-1)//z)
    Y=[]
    while start*den<t*a+b+3*t*d:
        assert t*a+b<=start*den and (start-a)%d==0
        Y.append(start)
        start+=d
    return Y


def test_scaling(C,d,out):
    H=pairs(C,d,out)
    for t,q in ((11,10),(2,1),(5,1)):
        total=0;nb=3*q*d
        yset=[]
        for b in range(nb):
            opts={a:candidates(a,d,t,q,b) for a in C}
            sites=[x for a in C for x in opts[a]]
            assert len(set(sites))==len(sites)
            if t==5:
                S={opts[a][i] for a in C for i in [0,1,3,4]}
                for x,y in H:
                    D=2*(opts[y][0]-opts[x][0])
                    assert D in (7*d,9*d)
                    if D==7*d:
                        S.remove(opts[x][4])
                        out['exception_repairs']+=1
            else:
                S=set(sites)
            assert free(S)
            yset.append(tuple(sorted(S)))
            total+=len(S)
            out['scalings']+=1
        if t==5:
            assert total==nb*4*len(C)-nb//3*len(H)
            assert 6*total>=23*len(C)*nb
        else:
            assert q*total==t*len(C)*nb
    out['center_families']+=1


def main():
    out=Counter()
    seen=set()
    n=13
    for d in range(1,7):
        for mask in range(1<<n):
            X={x for x in range(n) if mask>>x&1}
            if not sparse(X,d):
                continue
            C={x for x in X if x+d in X}
            S=X-C-{a+d for a in C}
            assert len(S)+2*len(C)==len(X)
            Z={x+d for x in S if x+2*d not in X and (d%2 or x+d//2 not in X)}
            assert not X&Z and free(X|Z)
            assert 2*len(Z)>=len(S)
            out['sparse_sets']+=1
            key=tuple(sorted(C)),d
            if key not in seen:
                test_scaling(key[0],d,out)
                seen.add(key)
    for d in (2,4,6,8):
        C=(0,5*d//2)
        assert sparse({a+i*d for a in C for i in range(2)},d)
        test_scaling(C,d,out)
    c=(1+F(12,23))/(2+F(11,10))
    assert c==F(350,713)
    A=F(2,3)*(1+c)
    assert A==F(2126,2139)
    assert A*(1+F(1,2**12))<F(995,1000)
    assert F(4,15)+2*F(11,30)==1
    assert 3**12*12<10**8
    print(json.dumps(dict(out),sort_keys=True,indent=2))


if __name__ == "__main__":
    main()

