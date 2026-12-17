from fractions import Fraction as Q
from itertools import combinations,product
from collections import Counter
assert __debug__
stats=Counter()
seen=set()
def bits(b):
    while b:
        yield b&-b
        b-=b&-b
def envelope(A):
    lines={}
    for a in A: lines[E[a]]=max(lines.get(E[a],0),a.bit_count())
    return lines
def val(F,x):
    return max(m-x*e for e,m in F.items())
def integrate(F,x):
    pts=sorted({x,Q(1)}|{Q(m-n,e-f) for (e,m),(f,n) in combinations(F.items(),2)
                          if x<Q(m-n,e-f)<1})
    return sum((b-a)*max(F,key=lambda e:F[e]-e*(a+b)/2) for a,b in zip(pts,pts[1:]))
def densities():
    for p in [2,3,5,7]:
        if p>N:continue
        ints=[f for f,d in ap if d%p==0]
        F=envelope(a for a in masks if not any(a&f==f for f in ints))
        R=sum(max(a.bit_count() for a in masks if not E[a] and a&~c==0)
              for c in [sum(1<<i for i in range(j,N,p)) for j in range(p)])
        assert val(F,0)==R and val(F,1)==r and integrate(F,Q(0))==R-r
        stats['positive deficits']+=R>r
        for t in [1,2,3,4,8,2**k*(2*N-1).bit_length()**(4*(k-1))]:
            x=Q(1,t)
            assert integrate(F,x)==val(F,x)-r
            stats['tail integrals']+=1
            for b in opts[t]:
                D=[sum(v&f!=0 for f,d in ap if b&f==f) for v in bits(b)]
                I=[sum(v&f!=0 for f in ints if b&f==f) for v in bits(b)]
                assert max(D)<=t
                for y in (x,x/2):
                    cost=sum(Q(i,k)*(1-y-y*(d-1)/k) for d,i in zip(D,I))
                    assert val(F,y)>=b.bit_count()-y*E[b]-cost
                    stats['prime bounds']+=1
def swaps(t,b):
    old=[(f,d) for f,d in ap if f&b==f]
    counts=Counter(d for f,d in old)
    ext=list(bits(full^b))
    ties=[]
    for v in bits(b):
        deg=E[b]-E[b^v]
        assert deg<t
        tight=[w for w in ext if E[b|w]-E[b]==t]
        for y,z in combinations(tight,2):
            a=sum(1 for w in (y,z) for f,d in ap if f&v and f&w and f&(b|w)==f)
            multi=sum(1 for f,d in ap if f&y and f&z and f&((b^v)|y|z)==f)
            assert a<=t-deg+multi
            stats['crowd pairs']+=1
        for w in ext:
            if E[b^v^w]==E[b]:ties.append((v,w))
    for (v,w),(u,z) in combinations(ties,2):
        if v==u or w==z:continue
        s=v|u;y=w|z;c=b^s^y
        ov=sum(1 for f,d in old if f&v and f&u)
        mu=sum(1 for f,d in ap if f&c==f and f&w and f&z)
        bl=sum(1 for i,j in ((v,w),(u,z)) for f,d in ap if f&j and not f&i and f&s and f&(b|j)==f)
        assert E[c]-E[b]==ov+mu-bl>=0
        stats['paired ties']+=1
        if E[c]>E[b]:
            stats['failed unions']+=1
            key=1+int(max(counts.values(),default=0)>=2 and any(counts[d]>=2 and f&s for f,d in old))
            if key not in seen:
                print('failed union',key,N,k,t,[i for i in range(N) if b>>i&1],[(i.bit_length()-1,j.bit_length()-1) for i,j in ((v,w),(u,z))],E[b],E[c],counts)
                seen.add(key)
    if N>10:return
    for c in masks:
        s=b&~c;y=c&~b
        delta=t*(s.bit_count()-y.bit_count())+E[c]-E[b]
        assert delta>=int(s.bit_count()>y.bit_count())
        stats['moves']+=1
        if delta==0 and s.bit_count()==y.bit_count() and s:
            lost=Counter(d for f,d in old if f&s)
            amount=sum(min(n,max(counts[d]-1,0)) for d,n in lost.items())
            gain=sum(1 for f,d in ap if f&c==f and f&y and counts[d]>=2-k*y.bit_count())
            assert amount<=gain
            stats['marked ties']+=amount>0
for N in range(3,15):
 for k in range(3,min(N,5)+1):
    full=(1<<N)-1;masks=range(full+1)
    ap=[(sum(1<<(i+j*d) for j in range(k)),d) for d in range(1,(N-1)//(k-1)+1) for i in range(N-(k-1)*d)]
    E=[sum(f&a==f for f,d in ap) for a in masks]
    r=max(a.bit_count() for a in masks if E[a]==0)
    opts={}
    for t in [1,2,3,4,8,2**k*(2*N-1).bit_length()**(4*(k-1))]:
        scores=[t*a.bit_count()-E[a] for a in masks];top=max(scores)
        opts[t]=[a for a in masks if scores[a]==top]
        if t in (2,3,4):
            def rank(a):
                return a.bit_count(), E[a]-len({d for f,d in ap if f&a==f})
            best=min(map(rank,opts[t]))
            for b in opts[t]:
                if rank(b)==best:swaps(t,b)
    if N<=10:densities()
print(stats)
N=13
A=Counter()
for a in range(1<<N):
    steps=tuple(d for d in range(1,7) for i in range(N-2*d)
                if all(a>>(i+j*d)&1 for j in range(3)))
    score=3*a.bit_count()-len(steps)
    if score>=22:A[score,a.bit_count(),steps]+=1
assert A=={(22,8,(1,1)):2,(22,8,(3,3)):2,(22,8,(4,4)):1}
print('N=13 direct triple check',A)
# Enumerate actual deletion outcomes with multiplicities. Verify score and damage.
for N in range(3,10):
 for k in range(3,min(5,N)+1):
    masks=range(1<<N)
    ap=[(sum(1<<(i+j*d) for j in range(k)),d) for d in range(1,(N-1)//(k-1)+1) for i in range(N-(k-1)*d)]
    E=[sum(f&a==f for f,d in ap) for a in masks]
    for t in (2,3,4,8):
        scores=[t*a.bit_count()-E[a] for a in masks];top=max(scores)
        for b in masks:
            if scores[b]!=top:continue
            old=[(f,d) for f,d in ap if f&b==f]
            for p in (2,3,5,7):
                if p>N:continue
                I=[f for f,d in old if d%p==0]
                if not I:continue
                D={v:sum(bool(v&f) for f,d in old) for v in bits(b)}
                deg={v:sum(bool(v&f) for f in I) for v in D}
                rem=Counter()
                for choices in product(*(list(bits(f)) for f in I)):
                    c=b
                    for v in choices:c&=~v
                    assert all(c&f!=f for f in I)
                    rem[c]+=1
                n=k**len(I)
                assert sum(rem.values())==n
                assert k*k*sum((top-scores[c])*cnt for c,cnt in rem.items())<=n*sum(deg[v]*(k*(t-1)-D[v]+1) for v in D)
                for f,d in old:
                    assert k*sum(cnt for c,cnt in rem.items() if f&c!=f)<=n*sum(deg[v] for v in bits(f))
                stats['outcomes']+=n
print('Exact deletion outcomes',stats['outcomes'])
