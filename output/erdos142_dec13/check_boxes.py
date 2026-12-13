"""Exact finite checks for boxes.tex. All proof steps for growing d are analytic."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, prod, lcm
from random import Random
from pathlib import Path

def echelon(rows):
    """Reduced basis with pivots and a common ambient row length."""
    pivots = {}
    for row in rows:
        v = [F(x) for x in row]
        for j, basis in pivots.items():
            if v[j]:
                v = [a-v[j]*b for a,b in zip(v,basis)]
        if not any(v):
            continue
        i = next(j for j,x in enumerate(v) if x)
        v = [a/v[i] for a in v]
        for j,basis in pivots.items():
            if basis[i]:
                pivots[j] = [a-basis[i]*b for a,b in zip(basis,v)]
        pivots[i] = v
    return pivots

def poly(a,t):
    return sum((F(v)*t**i for i,v in enumerate(a)),F(0))

def fit(times,values,degree):
    A = echelon([[t**i for i in range(degree+1)]+[v] for t,v in zip(times,values)])
    assert len(A) == degree+1
    coefs = [A[i][-1] for i in range(degree+1)]
    assert all(poly(coefs,t)==v for t,v in zip(times,values))
    return coefs

def congruence_test(D,S,Y):
    assert len(S)==4*D+1 and len(set(S))==len(S)
    size=[]
    for b in range(2*D):
        W = [[t**a for t in S] for a in range(D+b+1)]
        W += [[v*t**a for v,t in zip(y,S)] for y in Y for a in range(b+1)]
        mat = echelon(W)
        size.append(len(mat))
    delta = [y-x for x,y in zip(size,size[1:])]
    assert all(x>=y for x,y in zip(delta,delta[1:]))
    assert size[D]<=3*D+1 and size[-1]<=4*D
    j=next(i for i in range(len(S)) if i not in mat)
    c=[F(i==j) for i in range(len(S))]
    for i,v in mat.items():
        c[i]=-v[j]
    assert any(c)
    assert all(sum(h*w for h,w in zip(c,v))==0 for v in W)
    Bval=[h*prod(t-u for u in S if u!=t) for h,t in zip(c,S)]
    B=fit(S,Bval,D)
    assert any(B)
    A=[fit(S,[b*v for b,v in zip(Bval,y)],2*D) for y in Y]
    return size,B,A

def check_moments():
    rng = Random(1423)
    n=sing=sharp=holes=0
    for D in range(1,8):
        S=sorted(rng.sample(range(9*D+10),4*D+1))
        for r in range(D+1):
            # Poles away from S and exceptional rows on S. Clear denominators.
            roots=list(S[:r])+[-i-1 for i in range(D-r)]
            q=[prod(t-u for u in roots) for t in S]
            scale=lcm(*(b for b in q if b))
            Y=[]
            for j in range(3):
                A=[rng.randrange(-5,6) for _ in range(2*D-r+1)]
                Y.append([int(poly(A,t)*prod(t-u for u in S[:r])*scale/b) if b else rng.randrange(-6,6)
                          for b,t in zip(q,S)])
            size,B,A=congruence_test(D,S,Y)
            n+=1
            sharp+=size[D]==3*D+1
            sing+=size[0]==D+1
            holes+=any(poly(B,t)==0 for t in S)
        Y=[[t**D-2*t+1 for t in S]]
        size,B,A=congruence_test(D,S,Y)
        n+=1
        sing+=size[0]==D+1
    assert sharp>0 and holes>0 and sing>=7
    print('Rational rank cases',n,'sharp',sharp,'singular at a sample',holes,'polynomial',sing)

def check_degrees():
    for D in range(1,501):
        assert 3*D+2<=4*D+1
        assert 3*D+2+D*(2*D+1)+D*(D+1)<10*D*(D+1)
        assert (4*D+1)-(3*D-1)-2==D
        assert (4*D+1)-(2*D-1)-2==2*D
    for D in range(1,9):
        for k in range(4*D+1,8*D+3):
            Q=k**(10*D)
            assert factorial(3*D+2)*k**(D*(2*D+1)+D*(D+1))<Q**(D+1)
    print('Minor and interpolation degrees checked through D=500')

def check_examples():
    import json
    rows=json.loads(Path(__file__).with_name('balance_examples.json').read_text())
    assert [(item['k'],item['D']) for item in rows]==[(6,3),(7,4),(8,4)]
    for item in rows:
        k,D,L=[item[x] for x in ('k','D','L')]
        count=[[0]*(L+1) for _ in range(k)]
        assert all(isinstance(x,int) for x in (k,D,L))
        for col, mult in item['columns']:
            assert isinstance(mult,int) and mult>0 and len(col)==k and len(set(col))>1
            for t,value in enumerate(col):
                assert isinstance(value,int) and 0<=value<=L
                count[t][value]+=mult
            for _ in range(D+1):
                col=[b-a for a,b in zip(col,col[1:])]
            assert col and not any(col)
        assert all(row==count[0] for row in count) and min(count[0])>0
        print('Balanced example',k,D, 'dimension',sum(count[0]),'common counts',count[0])

def check_exponents():
    def integral_poly(start,end,slope,intercept):
        return slope*(end**2-start**2)/2+intercept*(end-start)
    a=F(2,5)
    assert integral_poly(0,a,3,-1)==F(-4,25)
    assert integral_poly(a,1,F(4,3),F(-1,3))==F(9,25)
    for n in range(2,156):
        for k in set([2**(n-1)+1,2**n-1,2**n]):
            total=0
            for j in range(n-1):
                D=2**j
                assert 2*D<k
                if 4*D<k:
                    m=(k-1)//(4*D)+1
                    assert 4*D*(m-1)<k and 8*D*(m-1)>=k
                if 5*j<=2*n:
                    assert n<=6 or 4*D<k
                    total+=3*j-n
                else:
                    assert D**4>k
                    total+=F(4*j-n,3)
                # Check the sufficient length condition for any h in (5).
                if min(D**4,k)>=512*D:
                    low,high=0,D+1
                    while low+1<high:
                        h=(low+high)//2
                        if 8*h<=D and D*(8*h)**3<=k: low=h
                        else: high=h
                    h=low
                    if h>=2:
                        b=(D+h)//h
                        R=8*h**2
                        assert 2*b*R**2<=384*D*h**3<=k
                        assert h*(h+3)//2<R+1
            assert abs(total-F(n*n,5))<=4*n
    print('Stage schedule checked for n=2..155, including both endpoints')

def check_integrality():
    # Small direct examples with wrapped polynomial words. Independently check
    # that replacing the added columns by centered representatives leaves
    # maximal square determinants unchanged, including nonzero minors.
    rng=Random(155)
    def det(matrix):
        a=[list(map(F,r)) for r in matrix]
        val=F(1)
        for j in range(len(a)):
            i=next((i for i in range(j,len(a)) if a[i][j]),None)
            if i is None:return 0
            if i!=j:
                val=-val
                a[i],a[j]=a[j],a[i]
            val*=a[j][j]
            for i in range(j+1,len(a)):
                if a[i][j]:
                    v=a[i][j]/a[j][j]
                    a[i]=[b-v*c for b,c in zip(a[i],a[j])]
        return val
    nonzero=0
    for D in range(1,6):
        for _ in range(9):
            s=3*D+2
            S=sorted(rng.sample(range(6*D+8),s))
            cs=[[F(rng.randrange(101),101) for j in range(D+1)] for i in range(D+1)]
            real=[[poly(c,t) for c in cs] for t in S]
            ys=[[v//1 for v in line] for line in real]
            shifted=[[F(1,3)-(v%1) for v in line] for line in real]
            def matrix(Z):
                return [[t**i for i in range(2*D+1)]+[t**j*v for j,v in enumerate(row)]
                        for t,row in zip(S,Z)]
            x,y=det(matrix(ys)),det(matrix(shifted))
            assert x==y and F(y).denominator==1
            nonzero+=bool(y)
    assert nonzero>20
    print('Equal determinants on 45 independent shifts, nonzero',nonzero)
if __name__=='__main__':
    assert __debug__
    check_degrees()
    check_moments()
    check_integrality()
    check_exponents()
    check_examples()
