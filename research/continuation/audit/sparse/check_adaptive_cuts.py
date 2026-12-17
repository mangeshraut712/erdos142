"""Exhaustive finite checks of the extraction and residual matching bounds.

All labelled 3-graphs on five vertices are used. These checks concern the
coverage-independent part of adaptive_cuts.tex. They do not assume any
asymptotic obstruction can be excluded from intervals.
"""
from collections import Counter
from itertools import combinations, product
from fractions import Fraction
import json


def subsets(V):
    A = V
    while A:
        yield A
        A = (A-1)&V
    yield 0


def maximal(edges):
    K = 0
    for e in edges:
        if e&K == 0:
            K |= e
    return K


def crossing(edges,S,V):
    return [e for e in edges if not (e&~V) and e&S and e&(V^S)]


def extraction(out,edges,opt,B,m,den):
    V = B
    A = Z = 0
    while V:
        for S in subsets(V):
            if not S or S.bit_count() > m:
                continue
            C = maximal(crossing(edges,S,V))
            j = C.bit_count()//3
            if den*j <= S.bit_count():
                assert not crossing(edges,S&~C,V&~C)
                assert not Z&C
                Z |= C
                A |= opt[S&~C]
                V &= ~(S|C)
                out["successful_cuts"] += 1
                break
        else:
            break
    assert opt[A] == A
    assert not crossing(edges,A,A|V)
    assert den*Z.bit_count() <= 3*B.bit_count()
    if V:
        assert V.bit_count() > m
    for S in subsets(V):
        if S and S.bit_count() <= m:
            J = maximal(crossing(edges,S,V)).bit_count()//3
            assert den*J > S.bit_count()
            out["residual_cuts"] += 1
    lb = A.bit_count()+opt[V].bit_count()
    assert lb <= opt[B].bit_count() <= lb+Z.bit_count()
    K = maximal(e for e in edges if e&~V == 0)
    j = K.bit_count()//3
    J = V&~K
    assert opt[A|J] == A|J
    assert j <= V.bit_count()-opt[V].bit_count()
    assert (A|J).bit_count() >= lb-2*(V.bit_count()-opt[V].bit_count())
    out["leaves"] += 1
    if den == 1000:
        r = opt[B].bit_count()
        a = Fraction(1,32)
        assert Z.bit_count() <= a*r
        if (A|V|Z).bit_count() > (1+12*a)*(A|J).bit_count():
            assert (A|V).bit_count() > (1+a/2)*r
            assert V.bit_count() > r/2000
            out["rejections"] += 1


def main():
    out = Counter()
    for n in [5]:
        H = [sum(1<<i for i in F) for F in combinations(range(n),3)]
        for F in range(1<<len(H)):
            edges = [e for i,e in enumerate(H) if F>>i&1]
            opt = {}
            for S in range(1<<n):
                if not any(e&~S==0 for e in edges):
                    opt[S] = S
                else:
                    opt[S] = max((opt[S^(1<<i)] for i in range(n)
                                 if S>>i&1),key=int.bit_count)
            out["hypergraphs"] += 1
            for B in range(1<<n):
                for m,den in product(range(1,B.bit_count()+1),(2,4,1000)):
                    extraction(out,edges,opt,B,m,den)
    for k in range(3,500):
        a = Fraction(1,8*k)
        assert (1+2*a)/(1+4*k*a) <= 1-2*(k-1)*a
        assert Fraction(2*k-3,k-1) >= Fraction(3,2)
        out["coefficient_tests"] += 1
    assert out["rejections"]
    print(json.dumps(dict(out),sort_keys=True,indent=2))


if __name__ == "__main__":
    main()

