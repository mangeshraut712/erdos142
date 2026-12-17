"""Exact tests of shift_gap.tex, including induced edges, partial rank constraints
and small trace expansions. These checks are finite and do not establish the
probabilistic asymptotic assertions."""
from itertools import combinations,product
from fractions import Fraction as Q
from collections import Counter
import json

if not __debug__:
    raise SystemExit("Assertions must be enabled")


def all_aps(sites):
    return {(x,(x+z)//2,z) for x,z in combinations(sorted(sites),2)
            if (x+z)%2==0 and (x+z)//2 in sites}


def ternary_tag(j):
    # positive, no nonconstant progression by carry-free {0,1} digits
    return 1+sum(3**i for i in range(j.bit_length()) if j>>i&1)


def realize(M,F,oriented):
    tags={d:ternary_tag(j) for j,d in enumerate(sorted({z-x for x,z in oriented}))}
    R=max(tags.values(),default=1)
    N=21*(4*R+1)*(2*M+1)
    def encode(a,b,c):
        assert 0<=a<21 and 0<=b<=4*R and 0<=c<=2*M
        out=1+a+21*(b+(4*R+1)*c)
        assert 1<=out<=N
        return out
    original={x:encode(0,0,2*x) for x in F}
    subs=[]
    mids=[]
    expected=set()
    for x,z in oriented:
        tag=tags[z-x]
        b,c=encode(2,2*tag,2*x),encode(10,2*tag,2*x)
        subs.extend((b,c))
        ab,bc,ac=encode(1,tag,2*x),encode(6,2*tag,2*x),encode(5,tag,x+z)
        mids.extend((ab,bc,ac))
        for trip in ((original[x],ab,b),(b,bc,c),(c,ac,original[z])):
            assert trip[0]+trip[2]==2*trip[1]
            expected.add(tuple(sorted(trip)))
    W=list(original.values())+subs+mids
    assert len(W)==len(set(W))==len(F)+5*len(oriented)
    actual=all_aps(set(W))
    assert actual==expected and len(actual)==3*len(oriented)
    deg=Counter(x for e in actual for x in e)
    assert all(deg[x]==1 for x in mids)
    assert all(deg[x]==2 for x in subs)
    return N,W,actual


def induced_tests():
    cases=Counter()
    for M in range(1,11):
        for n in range(1,M+1):
            for F in combinations(range(1,M+1),n):
                if all_aps(set(F)):
                    continue
                pairs=list(combinations(F,2))
                distances=sorted(set(z-x for x,z in pairs))
                # One orientation per positive distance exactly as in the proof.
                for signs in product((1,-1),repeat=len(distances)):
                    orient=dict(zip(distances,signs))
                    edges=[(x,z) if orient[z-x]>0 else (z,x) for x,z in pairs]
                    N,W,aps=realize(M,F,edges)
                    cases["models"]+=1
                    cases["induced_APs"]+=len(aps)
                    cases["tested_integer_pairs"]+=len(W)*(len(W)-1)//2
                    cases["max_stored_labels"]=max(cases["max_stored_labels"],len(W))
    return dict(cases)


def exact_path_ranks():
    # Three distinct original vertices, three directed edges. One edge uses a negative shift.
    F=(1,2,4)
    edges=[(1,2),(4,2),(1,4)]
    N,W,aps=realize(4,F,edges)
    m=len(W)
    ids={x:i for i,x in enumerate(W)}
    masks=[sum(1<<ids[x] for x in e) for e in aps]
    orig=(1<<len(F))-1
    intern=((1<<(len(F)+2*len(edges)))-1)^orig
    centers=((1<<m)-1)^orig^intern
    alpha=[0]*(1<<m)
    tests=0
    for s in range(1,1<<m):
        if all(s&e!=e for e in masks):
            alpha[s]=s.bit_count()
        else:
            alpha[s]=max(alpha[s^(1<<i)] for i in range(m) if s>>i&1)
        if s+1<1<<m:
            # This small odd-cycle example permits load 1/2 on all graph vertices.
            assert (s&orig).bit_count()+(s&intern).bit_count()+2*(s&centers).bit_count() <= 2*alpha[s]
            tests+=1
    assert alpha[-1]==4*len(edges)+1
    # Sum all edge constraints and singleton center bounds to see equality.
    assert len(aps)==9 and 3*len(aps)-2*alpha[-1]==1
    return dict(original=list(F),edges=edges,ambient=N,sites=W,all_APs=sorted(aps),
                proper_nonempty_local_tests=tests,alpha=alpha[-1],twice_P17=3*len(aps))


def matrix_mul(A,B):
    BT=list(zip(*B))
    return [[sum(x*y for x,y in zip(row,col)) for col in BT] for row in A]


def trace_test(F,M,p):
    # Matrices are scaled by m so that all entries are integers.
    n,m=len(F),2*M+1
    matrices=[[[m*(int((y-x-d)%m==0)+int((y-x+d)%m==0))-2 for y in F] for x in F]
              for d in range(m)]
    for i in range(n):
        for j in range(n):
            assert sum(A[i][j] for A in matrices)==0
    tested=0
    for word in product((0,1),repeat=2*p):
        indices=sorted(set(word))
        v=len(indices)
        total=0
        for shifts in product(range(m),repeat=v):
            labels=dict(zip(indices,shifts))
            A=matrices[labels[word[0]]]
            for c in word[1:]:
                A=matrix_mul(A,matrices[labels[c]])
            total+=sum(A[i][i] for i in range(n))
        if 1 in Counter(word).values():
            assert total==0
        assert abs(Q(total,m**(v+2*p)))<=n*4**(2*p)*Q(n,m)**v
        tested+=1
    return tested


if __name__=="__main__":
    assert all_aps({0,1,2,5,6,10})=={(0,1,2),(0,5,10),(2,6,10)}
    assert not all_aps({ternary_tag(i) for i in range(128)})
    # e < 3 is enough to make both elementary numerical margins exact.
    assert Q(50*3*50,2**2000)<Q(1,2**39)**50
    assert Q(1,2**39)/(1-Q(400,2**39))**2<Q(1,10**6)
    assert Q(300,1001)**1001<Q(1,10**8)
    assert Q(48,100)*Q(99,100)-Q(2,5)>Q(501,8000)
    assert Q(501,2**2010)<=Q(1,2**2000)
    out={"induced":induced_tests(), "triangle_subdivision":exact_path_ranks(),
         "trace_words":sum(trace_test(F,M,p) for F,M in [([1,2,4],4),([1,3,4,6],6)] for p in (1,2,3))}
    print(json.dumps(out,sort_keys=True,indent=2))
