"""Independent finite stress tests and coefficient inequalities for encoding.tex.
Python 3 standard library. The random-weight existence proof is analytic.
No claim of exhaustive testing on the astronomical proof grid.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod, comb
from random import Random
from collections import Counter
from pathlib import Path

def exponents():
    # All exponents are in units of r log k. We allow s, r, 192 <= k**r.
    A,V,N,T,B,L=1000000,501000,1041000,40000,41000,130000
    E=1000200
    assert A>=1+V+L+B
    assert 1+128+T<B
    assert E>=A+128+1 and V>=E//2
    assert 1+E-N<-T and B+1+V-N<-L
    assert N+V+2+128-(T-4)*128 < 0
    assert 3*B+1<L and L>T
    assert E+3+T<2000000
    assert 2*B+E+4<1100000
    src=Path(__file__).with_name('encoding.tex').read_text()
    assert all(str(v) in src for v in (A,V,N,T,B,L,E,2000000))
    print('Uniform grid and precision inequalities passed. Union exponent at most',
          N+V+2+128-(T-4)*128,'in units r^2 log k.')

def linear(x,a):
    return prod(x-y for y in a)

def delta(t):
    return prod(y-x for x,y in combinations(t,2))

def det_interpolation():
    # There is at least one deletion with the asserted small logarithmic loss.
    # We use log(d/(d-1)) <= 1/(d-1) and test this stronger rational bound.
    count=0
    for l in range(4,13):
        for h in range(2,l):
            for nodes in combinations(range(l),h):
                count+=1
                holes=set(range(l))-set(nodes)
                costs=[]
                for v in holes:
                    new=[x-int(x>v) for x in nodes]
                    d0=delta(nodes)
                    ds=[y-x for x,y in combinations(nodes,2) if x<v<y]
                    assert delta(new)*prod(ds)==d0*prod(d-1 for d in ds)
                    costs.append(sum((F(1,d-1) for d in ds),F(0)))
                assert sum(costs)<=comb(h,2)
                assert min(costs)<=F(comb(h,2),l-h)
    print('Deletion bound tested on',count,'sets of interpolation sites.')

    # Directly check determinant ratios for arbitrary nonconsecutive good sites.
    cnt=0
    for k in range(5,12):
        for h in range(2,min(5,k//2)+1):
            allsets=list(combinations(range(k),h))
            best=max(allsets,key=delta)
            lower={j:max(map(delta,combinations(range(j),h))) for j in range(h,k+1)}
            for j in range((k+1)//2,k+1):
                for good in combinations(range(k),j):
                    node=max(combinations(good,h),key=delta)
                    assert delta(best)>=delta(node)>=lower[j]
                    for t in node:
                        for v in best:
                            tail=[u for u in best if u!=v]
                            assert abs(linear(t,tail))<=abs(linear(v,tail))
                    cnt+=1
    print('Change of interpolation coordinates tested on',cnt,'good-site sets.')

def block_bound():
    rng = Random(391442)
    count=0
    for D in [1,2,5,25,255,256,511,512,513,1024,8193]:
        for k in (16*D,16*D+1,17*D+7,19*D+6):
            h=2*D+1
            assert 2*h<=k and k//2-h>=F(k,4)
            root=1<<((max(1,D//256)).bit_length()-1)
            assert 512*root>D and (root==1 or 128*root<=D//2)
            candidates=[1,4*D,max(1,D//4),max(1,D-1),max(1,D//1024)]
            for size in candidates:
                # Partition into arbitrary multiplicities, with one possible remainder.
                classes=Counter({size:k//size})
                if k%size:
                    classes[k%size]+=1
                m=sum(classes.values())
                assert m>=4 and 4*D*m>=k
                terms=[]
                r=2
                while r<=root:
                    nbad=sum(x*w for x,w in classes.items() if x<128*r)
                    terms.append(F(nbad,r))
                    assert D+128*r-1<=2*D
                    r*=2
                assert sum(terms)<=256*m
                count+=1
    print('Tree cost on',count,'patterns including threshold and degenerate cases.')
    for d in range(1,32):
        h=2*d+1
        for k in [16*d,16*d+1,18*d+11]:
            for b in [0,1,k//8,k//2,k-1]:
                miss=set(rng.sample(range(k),b))
                actual=[sum(t in miss for t in range(a,a+h)) for a in range(k-h+1)]
                assert min(actual)*k<=2*h*b
    for n in range(2,257):
        assert n-1+2*sum(range(n-1))==(n-1)**2
        for k in [2**(n-1)+1,2**n]:
            assert 2**(n-1) < k <= 2**n
            assert all(2*(2**j)<k for j in range(n-1))
    print('Block locations and product exponents passed for lengths through 2^256.')

def mod_det():
    # Independent exact toy analogue. A nonsingular integer Vandermonde
    # need not act bijectively modulo a composite. Over a prime avoiding
    # the determinant it permutes the grid. In the proof the domain is a torus.
    total=0
    for q in (5,7,11):
        for nodes in combinations(range(5),3):
            out=Counter(tuple(sum(a*t**j for j,a in enumerate(v))%q for t in nodes)
                        for v in product(range(q),repeat=3))
            assert len(out)==q**3 and max(out.values())==1
            total+=len(out)
    assert delta([0,2])%2==0
    print('Modular toy model checked',total,'image points on grids with invertible determinant.')

def amplify():
    # Check the argument that consecutive nearby fractions add without a carry.
    passed=0
    for B in range(2,9):
        fs={F(i,b) for b in range(1,B+1) for i in range(b)}
        tol=F(1,20*B**3)
        for f in fs:
            for u in range(-7,8):
                v=f+u*tol/7
                expected=[]
                for j in range(1,13):
                    w=(j*v)%1
                    dist,near=min((min(abs(w-g),1-abs(w-g)),g) for g in fs)
                    if dist>tol:
                        break
                    expected.append(near)
                    assert near==(f*j)%1 and abs(v-f)<=tol/j
                    passed+=1
    print('Rational refinement steps',passed)

if __name__=='__main__':
    assert __debug__
    exponents()
    block_bound()
    det_interpolation()
    mod_det()
    amplify()
