from itertools import product
from random import Random
from collections import Counter
from math import prod,gcd
from linear import aps
from catalog import bits,rank,count
from pairs import edges

def digits(u):
    return tuple(sum(3*9**j for j in range(u) if (mask>>j)&1) for mask in range(2**u))
def testdigits():
    for u in (1,2):
        R=9**u;T=digits(u);n=hits=0
        for l in range(1,R):
            if l%3==0:continue
            F=[[(l*x*x+t)%R for t in T] for x in range(R)]
            for x,y in product(range(R),repeat=2):
                z=(2*y-x)%R;h=y-x
                diff=2*l*h*h
                for i,j,k in product(range(len(T)),repeat=3):
                    w=F[x][i]+F[z][k]-2*F[y][j]
                    assert (w-diff-T[i]-T[k]+2*T[j])%R==0
                    assert (w%R==0)==(i==j==k and h%(3**u)==0)
                    hits+=w==0;n+=1
        print('digits',u,n,hits)
    assert [(3*x*x+t)%9 for x,t in zip(range(3),(0,0,3))]==[0,3,6]

def lifted():
    rng=Random(95);out=Counter()
    for u in [1,2]:
        R=9**u;T=digits(u)
        for side in (1,-1):
            for k in range(3,7):
                for run in range(20):
                    a=rng.randrange(1,9);q=rng.randrange(1,4);M=a*q*R
                    l=rng.choice([l for l in range(1,R) if gcd(l,R)==1])
                    X=8*M*R
                    sources={x+(0 if side>0 else X-M) for x in rng.sample(range(M),min(M,80))}
                    # Insert a target arithmetic progression going through distinct residues.
                    # Invert the chosen row translations to get its sources.
                    idx={}
                    for j in range(k):
                        y=2*M*R+j if side==1 else 6*M*R+j
                        t=rng.choice(T)
                        x=y-side*M*((side*l*y*y+t)%R)
                        assert (0<=x<X//2 if side>0 else X//2<=x<X)
                        idx[x%M]=x
                    sources={x for x in sources if x%M not in idx}|set(idx.values())
                    I={x+side*M*((side*l*x*x+t)%R):(x,t if side>0 else max(T)-t) for x in sources for t in T}
                    assert min(I)>=0 and max(I)<X and len(I)==len(T)*len(sources)
                    A=aps(I,k);assert A
                    old=rep=0
                    for y,d in A:
                        sites,labels=zip(*(I[y+j*d] for j in range(k)))
                        any_change=False
                        for j in range(k-2):
                            x,b,z=sites[j:j+3];f,g,h=labels[j:j+3]
                            w,r=divmod(2*b-x-z,M)
                            assert not r and abs(w)<2*R and (w-2*l*(x-b)**2-f-h+2*g)%R==0
                            any_change|=w!=0
                        if not any_change:
                            assert len(set(labels))==1;old+=1
                        if len(set(sites))!=k:rep+=1
                    assert old<=len(T)*len(aps(sources,k)) and rep<=k*(k-1)//2*len(sources)*len(T)**2
                    out['images']+=1;out['progressions']+=len(A);out['old']+=old
    print('integer lifts',out)
def cyclic():
    count=0
    for p in [3,5,7,9]:
        for u in product(range(3),repeat=p):
            s=[2*u[i]-u[i-1]-u[(i+1)%p] for i in range(p)]
            assert sum(s)==0 and sum(j*x for j,x in enumerate(s))%p==0
            d=[sum((p-1-j)*z for j,z in enumerate(s))//p]
            for j in range(p-1):d.append(d[-1]-s[j])
            assert d==[u[i]-u[i-1] for i in range(p)]
            fail=sum(2*u[i]!=u[i-h]+u[(i+h)%p] for i,h in product(range(p),repeat=2))
            assert 9*fail>=2*p*p or 3*fail>=2*p*(p-max(Counter(u).values()))
            count+=1
    print('cyclic',count)

def small():
    for n in (8,17):
        F=[10**8]*(n+1)
        for B in range(1<<n):
            e=count(B);j=B.bit_count();F[j]=min(F[j],e)
            if n==17:assert 25*e>=18*max(j-8,0)**2 and 36*j<=378+5*e
            else:assert j<=4+e
        print('all subsets',n,F)
    assert tuple(edges(8,219))==((0,3,6),(1,4,7))
    assert tuple(edges(70,814845684153344958669))==((0,3,6),(39,54,69))
    assert tuple(edges(7,91))==((0,3,6),)
    assert set(x+5*((x*x+2)%5-2) for x in bits(91))=={0,6,-2,9,11}
    B=set(bits(167));Y={x+5*((4*x*x+2*x+2)%5-2) for x in B}
    assert Y!=B and min(Y)>=0 and max(Y)<8 and len(aps(Y,3))==len(aps(B,3))==1
    print('tie',sorted(B),sorted(Y))
    for n,r,h,l,_ in (map(int,line.split()) for line in open('ranks2')):
        b=(h<<64)|l
        assert b.bit_length()<=n and b.bit_count()==r and count(b)==0
if __name__=='__main__':
    small();cyclic();testdigits();lifted()
