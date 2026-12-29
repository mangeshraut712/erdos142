"""Direct tests of the geometry and counting, separate from the limit argument."""
from itertools import combinations,product
from math import gcd
from collections import Counter
from random import Random
from find import edges,mask,bits,totals
rng=Random(142)
stats=Counter()
L=4
# Eight-site pattern with both 4-element color classes free.
b=[0,0,1,1]*2
E=edges(8,3)
e=totals(8,E)
assert max(x.bit_count() for x,q in enumerate(e) if not q)==4
assert all(len({b[t] for t in v})>1 for v in E)
def block(x):return x//L
def complete(x,y):
    yield 2*x-y
    yield 2*y-x
    if (x+y)%2==0:yield (x+y)//2
def template():
 for P in (1001,1089,1151):
    n=P+300
    for d in range(4*L+1,39):
        for a in range(0,300-7*d,7):
            for flip in (0,1):
                X=[a+d*j+P*(b[j]^flip) for j in range(8)]
                cells=set(map(block,X))
                assert len(cells)==8
                for i,j,h in E:
                    x,y,z=X[i],X[j],X[h]
                    assert abs(x+z-2*y) in (P,2*P) and 2*d*(j-i)<n
                    stats['mixed wraps']+=1
                for x,y in combinations(X,2):
                    for z in complete(x,y):
                        if 0<=z<n:
                            assert block(z) not in cells
                            stats['external completions']+=1
 # Removing separation can fail even with this same index pattern.
 bad=None
 for d in (1,2,3,4):
    P=1001
    X=[d*j+P*b[j] for j in range(8)]
    for x,y in combinations(X,2):
        for z in complete(x,y):
            if z not in X and z>=0 and block(z) in set(map(block,X)):bad=(x,y,z,d)
 assert bad
 print('spacing negative control',bad)
def maps():
 # All affine units and shifts for representative prime and composite periods.
 for P in (29,33,35,41,45):
    n=P+P//4; U=n-P
    for a in range(1,P):
        if gcd(a,P)!=1:continue
        for c in range(P):
            image=lambda x:(a*x+c)%P
            I=[x for x in range(U) if image(x)<U]
            assert len(I)+sum(image(x)<U for x in range(U,P))==U
            for Y in (list(range(U)),I):
                for i,j,h in edges(U,3):
                    if not {i,j,h}<=set(Y):continue
                    v=[image(z) for z in (i,j,h)]
                    if abs(v[1]-v[0])>P//2 or abs(v[2]-v[1])>P//2:continue
                    assert v[0]+v[2]==2*v[1]
                    stats['lifted triples']+=1
            stats['affine maps']+=1
 # Three-piece rank test on affine images of whole consecutive blocks.
 for _ in range(600):
    P=rng.choice((73,75,77,83,87))
    n=P+P//4
    a=rng.choice([z for z in range(1,P) if gcd(z,P)==1])
    c=rng.randrange(P)
    start=rng.randrange(n-7)
    for j in range(3):
        pts={x:y for x in range(8) for y in range(n) if 3*y//n==j and y%P==(a*(x+start)+c)%P}
        for v in E:
            if set(v)<=pts.keys():
                i,f,h=map(pts.get,v)
                assert i+ h==2*f and len({i,f,h})==3
                stats['block projections']+=1
        for z in range(256):
            assert len(pts.keys() & set(bits(z)))<=4+e[mask(pts.keys() & set(bits(z)))]
            stats['block checks']+=1
def edited():
 for n in (8,10,12):
    V=edges(n,3);total=totals(n,V);r=max(i.bit_count() for i,z in enumerate(total) if not z)
    for _ in range(16):
        groups={j for j in range((n+L-1)//L) if rng.randrange(3)}
        B={x for x in range(n) if block(x) in groups}
        full=[v for v in V if not set(v)<=B or len(set(map(block,v)))==1]
        e=totals(n,full)
        rank=max(i.bit_count() for i,z in enumerate(e) if not z)
        assert r<=rank<=r+3*len(groups)
        for y in range(1<<n):
            Y=set(bits(y));D=len(B-Y);T=Y-B
            lost=sum(set(v)<=B and not set(v)<=Y for v in full)
            fresh=sum(len(set(v)&T)==1 and set(v)<=Y for v in full)
            for H in (1,2,3,5):
                if lost<=H*D and fresh>=H*len(T):
                    assert H*len(Y)-e[y]<=H*len(B)-e[mask(B)]
                    stats['exchange cases']+=1
if __name__=='__main__':
    template();maps();edited()
    print('template tests',dict(stats))
# The maximizing interval of an edited example can be checked at its
# endpoints, because the score difference is linear after multiplying by t.
def edited_global():
    B=set(range(8))-{2}
    E=[v for v in edges(8,3) if 2 in v or v==(5,6,7)]
    counts=[sum(set(v)<=set(bits(x)) for v in E) for x in range(256)]
    assert counts==totals(8,E)
    assert max(x.bit_count() for x in range(256) if counts[x]==0)==6
    for t in (1,2,3,4,5):
        assert max(t*x.bit_count()-z for x,z in enumerate(counts))==t*len(B)-1
    assert max(6*x.bit_count()-z for x,z in enumerate(counts))==42>6*len(B)-1
    # A distinct statement from the edited result. At the ordinary price
    # the full edge family has much smaller free rank.
    assert max(x.bit_count() for x,z in enumerate(totals(8,edges(8,3))) if not z)==4
    print('edited global, n=8: rank 6; full rank 4; maximizing through price 5, failure at 6')
if __name__=='__main__':edited_global()

def general():
    test=Counter()
    for k in (3,4,5):
        J=13
        free=[i for i,z in enumerate(totals(J,edges(J,k))) if not z]
        a=max(free,key=int.bit_count)
        A=set(bits(a))
        t=min(range(1,7),key=lambda t:len(A & {i+t for i in A}))
        upper={i+t for i in A}-A
        assert upper and A
        for d in range(5*L,7*L):
            P=3001
            V=[d*i+(i in upper)*P for i in sorted(A|upper)]
            cells={block(v) for v in V}
            assert len(cells)==len(V)
            for x,y in combinations(V,2):
                x,y=sorted((x,y))
                for i,j in combinations(range(k),2):
                    if (y-x)%(j-i):continue
                    h=(y-x)//(j-i)
                    target=[x+(l-i)*h for l in range(k)]
                    assert any(block(z) not in cells for z in target)
                    test[k]+=1
    print('translated maximum-set pattern tests',dict(test))
if __name__=='__main__':general()
