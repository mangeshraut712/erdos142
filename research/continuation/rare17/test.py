from math import prod,gcd,ceil
from collections import Counter
from itertools import combinations,product
assert __debug__
A=[2*sum(x*3**i for i,x in enumerate(v)) for v in product(range(2),repeat=4)]
assert len(set(A))==16
for x,y,z,c in product(A,A,A,[-1,0,1]):
    assert ((x+z-2*y+c)%169==0)==(x==y==z and c==0)
# A naive unscaled version fails at a carry
assert (0+1-2*0-1)%169==0
print('digit and carry tests',3*16**3)
def ap(U,k):
    return {(x,y-x) for x in U for y in U if y>x and all(x+j*(y-x) in U for j in range(2,k))}
def insert(word,R):
    U={x+5*a+5*169*u+5*169*7*b for a,b in product(word,repeat=2) for x,u in R}
    return U
for R in [[(0,0),(1,1),(3,3)],[(4,6),(2,3),(3,1)]]:
    U=insert(A,R)
    assert len(U)==256*len(R) and not ap(U,3)
print('separated digit expansions checked')
def check(k,d,a,L):
    B=2*k*a; W=3*k*B**d
    shells={}
    for v in product(range(a),repeat=d):
        shells.setdefault(sum(x*x for x in v),[]).append(sum(x*B**i for i,x in enumerate(v)))
    S=max(shells.values(),key=len)
    R=[0,1,3,4]; t=5
    P=2*L**3; V=2*P*t
    E={(V*x+P*r+z+2*L*z*z,V*(W+x)) for x,r,z in product(S,R,range(L))}
    U={x+j*b for x,b in E for j in range(k)}
    assert len(E)==len(S)*L*len(R) and len(U)==k*len(E)
    assert ap(U,k)==E
    for b in {b for x,b in E}:
        assert b%L==0
        assert Counter(x%L for x,y in E if b==y)==Counter({z:len(R) for z in range(L)})
    return len(E)
for k in range(3,7):
    print('uniform fibers',k,[check(k,3,4,L) for L in (1,2,3,4,6)])
def parts(d,start=2):
    yield [d]
    for i in range(start,d):
        if d%i==0 and gcd(i,d//i)==1:
            for p in parts(d//i,i):yield [i]+p
tests=0
for k in range(3,6):
    ranks=[0]
    for n in range(1,15):
        E=[sum(1<<(x+i*b) for i in range(k)) for x,b in ap(set(range(n)),k)]
        rank=0
        for mask in range(1,1<<n):
            if any(mask&w==w for w in E):continue
            l=mask.bit_count(); rank=max(rank,l)
            U=[i for i in range(n) if mask>>i&1]
            for D in range(2,n+1):
                L=(n+D-1)//D; u=1+(n-L)//(2*L-1)
                assert u>= (D-1)/3
                for qs in parts(D):
                    # exp(l H) = l^l / product count^count for each marginal
                    den=prod(c**c for q in qs for c in Counter(i%q for i in U).values())
                    assert l**l*den <= ranks[L]**l*l**(l*len(qs))
                    tests+=1
        ranks.append(rank)
        for D in range(1,n+1):
            L=(n+D-1)//D; u=1+(n-L)//(2*L-1)
            assert rank>=ranks[u]*ranks[L]
print('free set marginal checks',tests)
