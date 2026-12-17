from fractions import Fraction as F
from math import lcm,prod,isqrt,gcd
from collections import Counter
from itertools import combinations
assert __debug__
def c(q,d):return F(1)+(F(1,q//d) if q%d else 0)
def powers(q):
    for p in range(2,q+1):
        if all(p%v for v in range(2,isqrt(p)+1)):
            d=p
            while d<=q:
                yield p,d
                d*=p
def weights(q):
    L=lcm(*range(1,q+1))
    pw=list(powers(q))
    assert L==prod(p for p,d in pw)
    H=lcm(3,*(c(q,d).denominator for p,d in pw))
    Z=prod(p**int(c(q,d)*H) for p,d in pw)
    assert L**H<=Z<=L**(2*H)
    return L,H,Z
L,H,Z=weights(60)
assert L==9690712164777231700912800 and Z<L**(5*H//3)
m=isqrt(4*L)//60
assert m==103766362376 and (60*m)**2<=4*L<(60*(m+1))**2
print('Q=60, H, m, exact strict comparison:',H,m,Z<L**(5*H//3))
def partitions(q,m,d):
    a,r=divmod(q,d)
    for j in range(a+1 if r else 1):
        rows=[]
        for t in range(a+1):
            if t==j:
                rows.extend(range((t*d+i)*m,(t*d+i+1)*m) for i in range(r))
            if t<a:
                start=(t*d+(r if t>=j else 0))*m
                rows.extend(range(start+i,start+d*m,d) for i in range(d))
        assert len(rows)==q and all(len(row)==m for row in rows)
        assert sorted(v for row in rows for v in row)==list(range(q*m))
        yield [sum(1<<v for v in row) for row in rows]
count=Counter()
for q in range(2,61):
    assert all(1<=c(q,d)<=2 for d in range(1,q+1))
    for d in range(1,q+1):
        for m in (1,2,7):
            for rows in partitions(q,m,d):count['partitions']+=1
for k in range(3,7):
    h=k-1
    rank=[0]*17
    for n in range(1,17):
        edges=[(sum(1<<(i+j*d) for j in range(k)),d) for d in range(1,n//h+1) for i in range(n-h*d)]
        valid=[]
        for U in range(1<<n):
            busy=0;steps=[]
            for mask,d in edges:
                if U&mask==mask:
                    if busy&mask:break
                    busy|=mask
                    steps.append(d)
            else:
                if not steps:rank[n]=max(rank[n],U.bit_count())
                else:valid.append((U,steps))
        for q in range(2,n+1):
            if n%q:continue
            m=n//q
            R=q*rank[m]
            L,H,Z=weights(q)
            for U,steps in valid:
                s=len(steps)
                delta=R-U.bit_count()+s
                assert delta>=0
                assert L**(H*s)<=Z**delta*prod(gcd(d,L) for d in steps)**H
                if n*n<=h*h*L:assert (4*h+1)*U.bit_count()<=4*k*R
                count['integer budget']+=1
            for d in range(1,q+1):
                for U,steps in valid:
                    delta=R-U.bit_count()+len(steps)
                    assert sum(b%d!=0 for b in steps)<=c(q,d)*delta
                    count['divisor']+=1
print(count)
for q in range(2,61):
    pp={p:d for p,d in powers(q)}
    assert prod(pp.values())==lcm(*range(1,q+1))
    assert sum(c(q,d) for d in pp.values())<=2*len(pp)
assert len(pp)==17 and 2*weights(60)[0]==19381424329554463401825600
print('union bound',1+sum(c(60,d) for d in pp.values()))
assert 1+sum(c(60,d) for d in pp.values())==F(1807,60)
