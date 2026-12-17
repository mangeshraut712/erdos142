"""Directed checks for the orthogonal rescaling and its numerical constants.
Requires gram_check.py. All assertions compare integers or rational numbers.
"""
from fractions import Fraction as Q
from math import factorial
from itertools import product
from random import Random
from gram_check import qroot
import json
if not __debug__:
    raise SystemExit("Enable Python assertions.")

def exponential(x, n=28):
    """Certified lower and upper bounds for exp(x), 0 <= x < n+2."""
    assert 0 <= x < n+2
    lo=sum((Q(x)**r / factorial(r) for r in range(n+1)),Q())
    first=Q(x)**(n+1)/factorial(n+1)
    return lo, lo+first/(1-Q(x)/(n+2))

def constants():
    a,b=qroot(Q(2),2,48)
    lo,hi=qroot(Q(2,3),2,48)
    wmin=Q(4,21)-Q(1,64)
    assert 1/(wmin*(1+wmin))<5
    assert Q(5,2)*Q(5,8)**2<1
    assert 2*(hi+1/a)/(1-hi**2) < Q(19,2)
    assert (b-Q(2,5))**2 < Q(11,10)
    assert Q(2,1)/(Q(11,10)*Q(19,2)**2) >= Q(1,50)
    assert 1/(a-Q(2,5))**2 < Q(99,100)
    for x0,x1 in [(lo,hi),(Q(1),Q(1))]:
        assert 4/(27*x0**4*(a-x1)**2)<Q(99,100)
    # Gaussian sum bounds use only pi<4 and e<3.
    assert exponential(1)[1] < 3
    root6=qroot(Q(6),2,48)[1]
    assert 2*b+2*root6*11<64
    assert 2*b+2*root6*(1+qroot(Q(200),2,48)[1])<96
    assert exponential(9)[0] > 4097
    out={}
    for m,target in [(7,Q(110,100)),(20,Q(166,100))]:
        # q is least even >= m L. j largest even <= q/3.
        # (2L+9)/(mL/3-2) decreases on L >= 4096.
        L=Q(4096)
        exponent=(2*L+9)/(m*L/3-2)
        expupper=exponential(exponent)[1]
        lower=2/(1+Q(1,200)+(expupper-1)/4+b/(m*L))**2
        assert lower > target
        out[str(m)] = {"L_min":4096,"M_strictly_above_millionths": (lower*10**6).__floor__()}
    # For q>=7L as chosen and B<=exp(3L), cost is <=11L^2.
    assert exponential(5)[0]>100
    assert (7*L+2)*3*L/2+(5+3*L)/2 < 11*L**2
    assert L>10
    return out

def local_orders():
    # Rational x, independent nearest-even rounding for each projection.
    # Evaluate the jth power directly, using a lower bound on sqrt(2).
    a=qroot(Q(2),2,62)[0]
    count=0
    for j in [64,66,80,126,188,256,384]:
        for k in range(257):
            x=Q(k,256)
            d=a-x
            mid=Q(2,5)<=x and x*x<=Q(2,3)
            if mid:
                w=x*x/(1-x*x)
                r=2*round(j*w/2)
                bound=3/(1+(w-1)**2/50)**j
            else:
                r=0 if x<Q(2,5) else 2*j
                bound=Q(99,100)**j
            assert r%2==0 and 0<=r<=2*j
            val=Q((j**j)*(r**r),(j+r)**(j+r)) / (x**(2*r)*d**(2*j))
            assert val <= bound
            count+=1
    for j,r,t,u in product([64,86],range(0,129,2),range(8),range(8)):
        assert j**j * r**r * (t+u)**(j+r) >= t**j * u**r * (j+r)**(j+r)
        count+=1
    return count

def dot(a,b):
    return sum((x*y for x,y in zip(a,b)), Q())

def moment(rows,prob,q):
    return sum((a*b*dot(x,y)**q for a,x in zip(prob,rows) for b,y in zip(prob,rows)),Q())

def residual(rows,prob,q):
    """Bound ||T_j||^2 upward by directed approximations to all denominators."""
    M=moment(rows,prob,q)
    assert M>0 and all(x[0]>=0 for x in rows)
    ml,mh=qroot(M,q,52)
    assert ml>0
    s2=qroot(2*ml,2,52)[0]
    dif=(qroot(Q(2),2,52)[0]-1)*qroot(ml,2,52)[0]
    den=[max(dif,s2-x[0]) for x in rows]
    assert min(den)>0
    j=2*(q//6)
    value=sum((prob[i]*prob[k]*(dot(rows[i][1:],rows[k][1:])/(den[i]*den[k]))**j
               for i,k in product(range(len(rows)),repeat=2)),Q())
    assert 0<=value<=4096
    return (value>0, value>1, any(x[0]**2>mh for x in rows))

def families():
    random=Random(142274)
    total=nz=above=clip=0
    for trial in range(48):
        n=2+trial%5
        probs=[random.randrange(1,12) for _ in range(n)]
        p=[Q(x,sum(probs)) for x in probs]
        rows=[[random.randrange(15)]+[random.randrange(-9,10) for _ in range(3)]
              for _ in range(n)]
        if trial%4==0:
            # A pair of almost identical features with opposite residual signs.
            rows=[[1,1] if i%2 else [1,-1] for i in range(n)]
        if trial%4==1:
            rows[0]=[200,0,0,1]
        if trial%4==2:
            rows=[[random.randrange(1,10),0] for _ in range(n)]
        if trial%4==3:
            rows=[[0,random.randrange(1,10)] for _ in range(n)]
        for q in [192,200,256]:
            z,a,c=residual(rows,p,q)
            total+=1; nz+=z; above+=a; clip+=c
    assert above>0 and clip>0 and total>nz>0
    return {"self_checks":total,"positive_residual":nz,"above_one":above,"clipped":clip}

def diagonal():
    """Unequal projections, diagonal law, exactly zero edge inner products."""
    checks=0
    for n in [2,4,6,8,10]:
        m=n//2
        for h in [0,1,2,4]:
            raw=[1+h*i for i in range(m)]
            a=[Q(t*m,sum(raw)) for t in raw]
            b=a[::-1]
            vv=[]; ww=[]
            for i in range(m):
                for sig in [-1,1]:
                    u=[sig*int(i==k) for k in range(m)]
                    vv.append([a[i]]+[a[i]*x for x in u])
                    ww.append([b[i]]+[-b[i]*x for x in u])
            p=[Q(1,n)]*n
            assert all(dot(u,v)==0 for u,v in zip(vv,ww))
            assert all(sum(r[k] for r in A)==(n if k==0 else 0)
                       for A in [vv,ww] for k in range(m+1))
            for q in [192,256]:
                j=2*(q//6)
                lo,_=qroot(max(moment(vv,p,q),moment(ww,p,q)),q,52)
                left=2*qroot(2/lo,2,52)[1]-2
                right=(qroot(Q(4097*n),j,52)[0]-1)/2 + 2*qroot(Q(2),2,52)[0]/q
                assert left<=right
                # Exact regular simplex formula, independent of the paired test.
                gram=[[Q(1+int(i==j)) if i==j else Q(n-2,n-1)
                       for j in range(n)] for i in range(n)]
                val=sum(sum(t**q for t in row) for row in gram)/n**2
                assert val==Q(2**q,n)+Q(n-1,n)*Q(n-2,n-1)**q
                checks+=1
    return checks

if __name__=="__main__":
    print(json.dumps({"constants":constants(),"local_checks":local_orders(),
      "residual_checks":families(),"coupled_checks":diagonal()},sort_keys=True,indent=2))

