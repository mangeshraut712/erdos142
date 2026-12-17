from fractions import Fraction as F
from math import prod, lcm, isqrt, gcd
from itertools import combinations
assert __debug__

def powers(q,h):
    for p in range(2,2*q):
        if any(p%i==0 for i in range(2,isqrt(p)+1)): continue
        d=p
        while h*d<(h+1)*q:
            yield p,d
            d*=p

def coeff(q,h,d):
    if d<=q:
        return F(1), F(1) if q%d==0 else 1+F(1,q//d)
    return 1-h*F(d-q,q), F(d,q)

q,h=60,2
terms=[(p,*coeff(q,h,d)) for p,d in powers(q,h)]
D=lcm(*(x.denominator for _,a,b in terms for x in (a,b)))
A=prod(p**int(a*D) for p,a,b in terms)
B=prod(p**int(b*D) for p,a,b in terms)
assert A**50 > (5*10**30)**(50*D)*B*60**D
print('exact threshold OK', D)

def ap(U,h):
    return {(x,y-x) for x in U for y in U if x<y and all(x+i*(y-x) in U for i in range(2,h+1))}

def construct(q,h):
    L=lcm(*range(1,q+1))
    steps=[L]*q
    for p,d in powers(q,h):
        if d>q:
            steps.sort()
            for i in range(q-h*(d-q)): steps[i]*=p
    assert max(steps)**q <= prod(steps)*(2*q)**q
    assert prod(steps)==prod(p**min(q,q-h*(d-q)) for p,d in powers(q,h))
    for d in range(1,2*q+1):
        assert sum(b%d==0 for b in steps)>=min(q,q-h*(d-q))
    W=2*h*max(steps)+1
    starts=[W*sum(((i>>j)&1)*3**j for j in range(q.bit_length())) for i in range(q)]
    U={x+t*b for x,b in zip(starts,steps) for t in range(h+1)}
    assert len(U)==(h+1)*q and ap(U,h)==set(zip(starts,steps))
    assert max(U)<2*W*q*q
for q in range(2,101):
    for h in range(2,7): construct(q,h)
print('495 induced constructions OK')

count=0
for h in range(2,6):
    for n in range(2,17):
        edges=[(x,b,sum(1<<(x+t*b) for t in range(h+1))) for x in range(n) for b in range(1,(n-1-x)//h+1)]
        matchings=[]
        def walk(mask,steps,j):
            if steps: matchings.append(steps)
            for i in range(j,len(edges)):
                x,b,u=edges[i]
                if mask&u: continue
                M=mask|u
                if sum(M&w==w for _,_,w in edges)==len(steps)+1:
                    walk(M,steps+[b],i+1)
        walk(0,[],0)
        for q in range(2,n+1):
            if n%q or not matchings:continue
            m=n//q
            rank=max(u.bit_count() for u in range(1<<m) if all(u&w!=w for _,_,w in edges))
            for steps in matchings:
                s=len(steps)
                delta=q*rank-h*s
                assert delta>=0 and sum(h*b>=m for b in steps)<=delta
                for d in range(1,2*q+1):
                    a,c=coeff(q,h,d)
                    assert sum(b%d==0 for b in steps)>=a*s-c*delta
                count+=1
print(count,'interval matching checks OK')

def digit_example(A,b,h):
    halves=[[a for a in A if (a%b<(b+1)//2)==flag] for flag in (True,False)]
    kept=max(halves,key=len)
    offset=0 if kept is halves[0] else (b+1)//2
    starts=[b*(2*h+1)*(a//b)+a%b-offset for a in kept]
    U={x+b*j for x in starts for j in range(h+1)}
    assert 2*len(starts)>=len(A)
    assert len(U)==len(starts)*(h+1) and all(0<=y<(2*h+1)*length for y in U)
    assert ap(U,h)=={(x,b) for x in starts}

cases=0
for length in range(1,12):
    for h in range(2,6):
        for u in range(1<<length):
            S={i for i in range(length) if (u>>i)&1}
            if ap(S,h):continue
            for b in range(1,length+1):
                if length%b==0:
                    digit_example(S,b,h)
                    cases+=1
print(cases,'digit checks OK')

def outputs(x,b):
    j=(7*x-8*x-8*b)//(8*b)+1
    return {x+j*b,x+(j+1)*b}

def paircheck(m,d):
    labels=[]
    for b in (d,2*d):
        for x in range(b,10*m-b):
            if (x-b)//m!=(x+b)//m:continue
            out=outputs(x,b)
            assert len(out)==2 and all(-8*b<=7*x-8*y<8*b for y in out)
            assert all(-m<16*y<14*(10*m-1)+m for y in out)
            labels.append(({x-b,x,x+b},out))
    count=0
    for size in (2,3):
        for subset in combinations(labels,size):
            V=set().union(*(a for a,o in subset))
            if len(V)!=3*size or len(ap(V,2))!=size:continue
            Y=set().union(*(o for a,o in subset))
            assert len(Y)==2*size and not ap(Y,2) and max(Y)-min(Y)<9*m
            count+=1
    return count
print(sum(paircheck(m,d) for m in range(3,9) for d in range(1,4)),'local compression checks OK')
