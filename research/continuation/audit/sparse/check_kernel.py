"""Finite exact checks for kernel_transfer.tex and the parent torus encoding.
All probabilities and heights are rational or integral. The asymptotic proof
does not rely on these finite examples.
"""
from fractions import Fraction as Q
from itertools import product,combinations
from collections import Counter
from math import prod
import json

if not __debug__:
    raise SystemExit("Python assertions required")


def matmul(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]


def reflection(L,u):
    # Independent construction as a quotient of a cyclic triangular convolution.
    assert 0<=u<L
    classes=[(i,2*L-1-i) for i in range(L)]
    tri=Counter((a-b)%(2*L) for a,b in product(range(u+1),repeat=2))
    K=[[sum(Q(tri[(j-i)%(2*L)],(u+1)**2) for j in cls) for cls in classes]
       for i in range(L)]
    assert all(sum(row)==1 for row in K)
    assert K==[list(row) for row in zip(*K)]
    # Factorization through all 2L cyclic noise outcomes proves PSD exactly.
    B=[[sum(Q(int((j-a)%(2*L)<=u),u+1) for a in pair) for j in range(2*L)]
       for pair in classes]
    assert matmul(B,[list(c) for c in zip(*B)])==[[2*v for v in row] for row in K]
    for i,row in enumerate(K):
        for j,z in enumerate(row):
            raw=Q(max(0,u+1-abs(i-j)),(u+1)**2)
            assert raw<=z<=2*raw
            if u<=i<L-u:
                assert z==raw
    return K


def product_example():
    # One block of two disjoint boxes, one interval block, both refreshed.
    K1,K2=reflection(3,1),reflection(2,1)
    A=[[Q(1,4)*Q(1,6)+Q(3,4)*K1[i%3][j%3]*(i//3==j//3)
        for j in range(6)] for i in range(6)]
    B=[[Q(1,3)*Q(1,2)+Q(2,3)*K2[i][j]
        for j in range(2)] for i in range(2)]
    sites=list(product(range(6),range(2)))
    K=[[A[i][j]*B[a][b] for j,b in sites] for i,a in sites]
    assert all(sum(row)==1 for row in K)
    n=len(K)
    for mask in range(1,1<<n):
        ids=[i for i in range(n) if mask>>i&1]
        mass=sum(K[i][j] for i in ids for j in ids)
        mu=Q(len(ids),n)
        assert mass/n>=mu**2
        # Test one small exponent on this finite product, without floats.
        assert (mass/n)**128<=mu**129
    return (1<<n)-1


def acceptance():
    # Exhaust the first random stage on a nonconstant kernel, including loops.
    gamma=7
    V=[0,2,5]
    K=[[Q(1,2), Q(1,3), Q(1,6)],
       [Q(1,3), Q(1,4), Q(5,12)],
       [Q(1,6), Q(5,12), Q(5,12)]]
    assert all(sum(row)==1 for row in K)
    pi=[Q(x,16) for x in (4,1,3,2,2,3,1)]
    assert sum(pi)==1
    C=8
    expected=[[Q(0) for _ in V] for _ in V]
    outcomes=0
    for h,p in enumerate(pi):
        pairs=[(i,j) for i,x in enumerate(V) for j,y in enumerate(V) if (y-x)%gamma==h]
        probs=[K[i][j]/C/p for i,j in pairs]
        assert all(Q(0)<=v<=Q(1) for v in probs)
        total=0
        for bits in product([False,True],repeat=len(pairs)):
            R=[[0 for _ in V] for _ in V]
            weight=prod(a if b else 1-a for b,a in zip(bits,probs))
            total+=weight
            for keep,(i,j) in zip(bits,pairs):
                if keep:
                    R[i][j]+=1
                    R[j][i]+=1
            assert all(sum(row)<=2 for row in R)
            for i,j in product(range(len(V)),repeat=2):
                expected[i][j]+=weight*p*R[i][j]
            outcomes+=1
        assert total==1
    assert expected==[[2*z/C for z in row] for row in K]
    return outcomes


def all_aps(sites):
    return {(x,(x+z)//2,z) for x,z in combinations(sorted(sites),2)
            if (x+z)%2==0 and (x+z)//2 in sites}


def code(j):
    return 1+sum(3**b for b in range(j.bit_length()) if j>>b&1)


def torus(primes,Qgrid,shifts,second_sheet=True,omit_color=False):
    # Each coordinate has B=[0,1) and optionally its antipodal translate.
    # The exact potential is 2(x mod 2)^2 on this union. The nearest two
    # endpoints of different sheets are at distance >1, so kappa_0=1 works.
    M=prod(primes)
    assert M%2 and all(Qgrid<=10*p and p<=10*Qgrid for p in primes)
    theta=Q(1,1000*Qgrid**2)
    def point(x):
        return tuple(Q(4*(x%p),p) for p in primes)
    coords={x:point(x) for x in range(M) if all(
        y%2<1 and (second_sheet or y<1) for y in point(x))}
    P={x:sum(2*(y%2)**2 for y in vec) for x,vec in coords.items()}
    H={x:int(p//theta) for x,p in P.items()}
    modular=0
    for x,y in product(coords,repeat=2):
        z=(2*y-x)%M
        if z not in coords:
            continue
        dist=sum(min((v-w)%4,(w-v)%4)**2 for v,w in zip(coords[x],coords[z]))
        defect=P[x]+P[z]-2*P[y]
        assert defect>=dist/2
        if dist<1:
            assert defect==dist
        assert (H[x]+H[z]-2*H[y]>0)==(x!=z)
        modular+=1
    edges=[(x,(x+h)%M,h) for h in shifts for x in coords if (x+h)%M in coords]
    assert all(1<=h<=(M-1)//2 for h in shifts)
    increments={H[z]-H[x] for x,z,h in edges}
    # First-fit partition of the tested increments into free classes.
    classes=[]
    assignments={}
    for w in sorted(increments):
        i=next((i for i,cls in enumerate(classes)
                if all((2*b-w) not in cls for b in cls)),len(classes))
        if i==len(classes):
            classes.append(set())
        assignments[w]=i
        classes[i].add(w)
    assert all(not all_aps(C) for C in classes)
    def tag(x,z,h):
        w=H[z]-H[x]
        return h, (8*theta*w)//1, w%8, 0 if omit_color else assignments[w]
    counts=Counter(tag(*e) for e in edges)
    palette={t:code(j) for j,t in enumerate(sorted(counts))}
    assert not all_aps(set(palette.values()))
    R=max(palette.values())
    def label(a,b,x,z):
        return 1+a+21*b+21*(4*R+1)*(x+z+(4*M+1)*(H[x]+H[z]))
    originals={x:label(0,0,x,x) for x in coords}
    sites=list(originals.values())
    prescribed=set()
    for x,z,h in edges:
        u=palette[tag(x,z,h)]
        ab,b,ac,bc,c=(label(1,u,x,x),label(2,2*u,x,x),label(5,u,z,z),
                      label(6,2*u,x,z),label(10,2*u,z,z))
        sites.extend((ab,b,ac,bc,c))
        for e in ((originals[x],ab,b),(b,bc,c),(c,ac,originals[z])):
            assert e[0]+e[2]==2*e[1]
            prescribed.add(tuple(sorted(e)))
    assert len(sites)==len(set(sites))
    actual=all_aps(set(sites))
    assert prescribed<=actual and len(prescribed)==3*len(edges)
    if omit_color:
        assert len(actual)>len(prescribed)
    else:
        assert actual==prescribed
    return dict(primes=primes,n=len(coords),M=M,modular_midpoints=modular,
                graph_edges=len(edges),sites=len(sites),APs=len(actual),
                omitted_colors=omit_color,extraneous=len(actual-prescribed),
                colors=len(classes),used_tags=len(palette),maximum_tag_size=max(counts.values()))


if __name__=="__main__":
    tests=0
    for L in range(1,15):
        for u in range(L):
            reflection(L,u)
            tests+=1
    report={"reflection_tests":tests,"product_subsets":product_example(),
            "acceptance_outcomes":acceptance(),
            "realizations":[torus([7,11],11,range(1,39)),
                            torus([257],257,[1,3,7],False),
                            torus([257],257,[1,3,7],False,True)]}
    print(json.dumps(report,indent=2,sort_keys=True))
