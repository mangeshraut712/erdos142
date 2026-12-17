from fractions import Fraction as F
from math import prod,lcm,isqrt
from itertools import combinations,product
from collections import Counter
assert __debug__

def loss(d,q,h,x):
    if d>q: return (h*(d-q)+d*x)/q
    return x*(1 if q%d==0 else 1+F(1,q//d))

# Exact rational weights. A coarse grid keeps integer powers small.
def weights(t,x):
    pairs=[]
    for p in range(2,90):
        if any(p%i==0 for i in range(2,isqrt(p)+1)): continue
        d=p; best=F(1); pick=None
        while d<90:
            u=F(int(3000*(1-loss(d,60,2,x)/t)),3000)
            if u>F(1,d):
                w=u*(d-1)/(1-u)
                value=w**int(3000*u)/(1+(w-1)/d)**3000
                assert (u*3000).denominator==1
                if value>best:best=value;pick=(d,w,u)
            d*=p
        if pick:pairs.append(pick)
    return pairs

def certify(t,x,bound):
    pairs=weights(t,x)
    P=prod(w**int(u*3000) for d,w,u in pairs)
    Z=prod(1+(w-1)/d for d,w,u in pairs)
    assert P>(Z*bound*(2+x)/(120*t))**3000
    print('certified',t,x,bound,[d for d,w,u in pairs])

certify(F(9,100),F(1,500),10**24)
certify(F(1,10),F(1,500),4*10**24)

def aps(U,h):
    return {(x,b-x) for x in U for b in U if x<b and all(x+i*(b-x) in U for i in range(2,h+1))}
def test_small():
    trials=0
    for n in range(2,18):
        for h in range(2,6):
            choices=[(x,b,sum(1<<(x+i*b) for i in range(h+1))) for x,b in aps(set(range(n)),h)]
            for q in range(2,n+1):
                if n%q:continue
                m=n//q
                r=max(v.bit_count() for v in range(1<<m) if not any(v&w==w for _,_,w in choices))
                def walk(mask,j,S):
                    nonlocal trials
                    if S:
                        trials+=1
                        slack=q*r-h*len(S)
                        assert slack>=0
                        I=[b for x,b in S if x//m==(x+h*b)//m]
                        assert len(S)-len(I)<=slack
                        for d in range(2,2*q+1):
                            assert sum(b%d!=0 for x,b in S)<=len(S)*loss(d,q,h,F(slack,len(S)))
                        for l in range(1,len(I)+1):
                            for T in combinations(I,l):
                                W=lambda b: (3 if b%2==0 else 1)*(5 if b%3==0 else 1)
                                Z=F(2)*F(7,3)
                                P=prod(W(b) for b in T)
                                C=sum(x*x for x in Counter(T).values())
                                assert (l*l)**l*P <= (C*Z*F(m,h))**l
                    for i in range(j,len(choices)):
                        x,b,u=choices[i]
                        if mask&u:continue
                        v=mask|u
                        if sum(v&w==w for _,_,w in choices)==len(S)+1:
                            walk(v,i+1,S+[(x,b)])
                walk(0,0,[])
    print('small matching tests',trials)

def sphere(k,D,a,L):
    # a digit values, dimension D
    B=2*k*a
    shells={}
    for tup in product(range(a),repeat=D):
        shells.setdefault(sum(t*t for t in tup),[]).append(sum(x*B**i for i,x in enumerate(tup)))
    A=max(shells.values(),key=len)
    W=3*k*B**D
    S={(L*x,L*(W+x)) for x in A}
    U={x+i*b for x,b in S for i in range(k)}
    assert len(U)==k*len(S) and aps(U,k-1)==S
    assert len({b for x,b in S})==len(S)
    return len(S)

test_small()
for k in range(3,8):
    print('distinct-step construction',k,[sphere(k,d,a,lcm(*range(1,61))) for d,a in [(3,4),(4,5),(5,4)]])
