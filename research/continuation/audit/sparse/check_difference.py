"""Exact carry and finite transport tests, reading the certificate in the proof."""
from collections import Counter
from itertools import product
from pathlib import Path
import re
import json


def certificates(out):
    tex=Path(__file__).with_name("difference_obstruction.tex").read_text()
    A=tuple(map(int,re.search(r'A=\(([0-9,]+)\)',tex).group(1).split(",")))
    assert len(A)==len(set(A))==8
    assert set(range(21))-{(x-y)%21 for x,y in product(A,A)}=={10,11}
    mats=re.findall(r"\\begin\{pmatrix\}(.*?)\\end\{pmatrix\}",tex,re.S)
    assert len(mats)==2
    for sign,s,m in zip((1,-2),mats,(504,672)):
        mat=[[int(x) for x in row.split("&")] for row in s.split("\\\\")]
        assert len(mat)==8
        assert all(len(r)==8 and sum(r)==m//8 and min(r)>=0 for r in mat)
        assert all(sum(c)==m//8 for c in zip(*mat))
        W=Counter({(A[i],A[j]):w for i,row in enumerate(mat)
                   for j,w in enumerate(row) if w})
        C=Counter()
        for (x,y),w in W.items():C[(x+sign*y)%21]+=w
        assert C==Counter({a:m//21 for a in range(21)})
        out['certified_aggregates']+=2*8+21
        yield A,sign,W,m


def digits(A,sign,W,m,out):
    for M in range(1,20):
        q=21*M
        D={a*M+i for a in A for i in range(M)}
        S=Counter()
        for (a,b),w in W.items():
            for i,j in product(range(M),repeat=2):
                S[a*M+i+sign*(b*M+j)]+=w
                out['fine_weighted_pairs']+=1
        carries=(-2,-1,0) if sign==-2 else (0,1)
        for c in carries:
            C=Counter()
            for s,w in S.items():
                assert (s+c)//q in carries
                C[(s+c)%q]+=w
            assert C==Counter({a:m*M//21 for a in range(q)})
            out['carry_tests']+=1
        for x,y,c in product(D,D,(-1,0)):
            z=x-y+c
            assert z//q in (-1,0)
            assert not 10*M<=z%q<11*M
            out['borrow_tests']+=1


def free(S,k):
    if len(S)<k:return True
    return all(any(x+j*(y-x) not in S for j in range(2,k))
               for x,y in product(S,S) if x<y)


def partition(Y,k):
    parts=[]
    for a in sorted(Y):
        for T in parts:
            if free(T|{a},k):
                T.add(a)
                break
        else:parts.append({a})
    labels=set()
    j=0
    while len(labels)<len(parts):
        if free(labels|{j},k):labels.add(j)
        j+=1
    return {x:j for B,j in zip(parts,sorted(labels)) for x in B},max(labels)+1


def lift(A,sign,W,m,out):
    d=2;q=21**d
    Y={x+21*y for x,y in product(A,A)}
    assert len(Y)==8**d
    assert len({x-y for x,y in product(Y,Y)})<=2*20**d
    for k in (3,4,5):
        tags,T=partition(Y,k)
        f={x:x+2*q*tags[x] for x in Y}
        E=set(f.values())
        assert len(E)==len(Y) and max(E)<2*q*T and free(E,k)
        assert len({x-y for x,y in product(E,E)})<=4*T*20**d
        P=Counter();Q=Counter();R=Counter()
        for (a,b),(c,d1) in product(W,W):
            x,y=f[a+21*c],f[b+21*d1]
            weight=W[a,b]*W[c,d1]
            P[x,y]+=weight;Q[x+sign*y]+=weight;R[(x+sign*y)%q]+=weight
            out['lifted_weighted_pairs']+=1
        assert sum(P.values())==m*m
        assert all(sum(P[x,y] for y in E)*len(E)==m*m for x in E)
        assert all(sum(P[x,y] for x in E)*len(E)==m*m for y in E)
        assert R==Counter({s:m*m//q for s in range(q)})
        assert max(Q.values())*q<=m*m
        F={0,1,3,4}
        assert free(F,k)
        V={x+6*q*T*y for x,y in product(E,F)}
        assert free(V,k)
        assert len({x-y for x,y in product(V,V)})<=2*6*T*5*20**d
        # The two integer output levels can be decoded uniquely.
        U={x+sign*y for x,y in product(E,E)}
        H={x+sign*y for x,y in product(F,F)}
        assert len({u+6*q*T*h for u,h in product(U,H)})==len(U)*len(H)
        out['free_lifts']+=1


def main():
    out=Counter()
    for args in certificates(out):
        digits(*args,out)
        lift(*args,out)
    print(json.dumps(dict(out),indent=2,sort_keys=True))


if __name__=='__main__':main()

