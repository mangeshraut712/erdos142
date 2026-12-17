from itertools import combinations
from functools import lru_cache
from fractions import Fraction as F
from math import ceil
assert __debug__
@lru_cache(None)
def rows(n,k):
    return [(x,d,sum(1<<(x+i*d) for i in range(k))) for d in range(1,n) for x in range(n-(k-1)*d)]
@lru_cache(None)
def rank(n,k):
    return max(A.bit_count() for A in range(1<<n) if not any(A&w==w for x,d,w in rows(n,k)))
def families(n,k):
    E=rows(n,k)
    def walk(mask,j,t):
        if t:yield mask,t
        for i in range(j,len(E)):
            w=E[i][2]
            if w&mask:continue
            v=w|mask
            if sum(u&v==u for x,d,u in E)==t+1:
                yield from walk(v,i+1,t+1)
    yield from walk(0,0,0)
def aps(n):
    for x in range(n):
        yield x,2*n+1,1,1<<x
        for d in range(1,n-x):
            A=1<<x
            for l,y in enumerate(range(x+d,n,d),2):
                A|=1<<y
                yield x,d,l,A
def cover(U,n,m):
    full=[A for x,d,l,A in aps(n) if l==m]
    pats=set(A&U for A in full)
    # shorter rows need not extend to length m
    pats.update(A&U for x,d,l,A in aps(n) if l<m)
    states={0}
    for _ in range(n//m):
        states={a|b for a in states for b in pats}
        yield max(s.bit_count() for s in states)
        if U in states:return
fc=rc=cc=mc=0
best={}
for n in range(2,19):
    for Q in range(2,n+1):
        if n%Q:continue
        m=n//Q
        geo=[]
        for x,d,l,A in aps(n):
            y=x+(l-1)*d
            a=((x+m-1)//m)*m
            j=max(0,(y+1-a)//(d*m))
            assert j*m>l-2*m
            if j:
                assert a+j*d*m<=n
                start=a+(x-a)%d
                core=sum(1<<(start+t*d) for t in range(j*m))
                assert core&A==core
            geo.append((l,A,j))
        for k in range(3,7):
            r=rank(m,k)
            for U,s in families(n,k):
                fc+=1
                z=k*s
                h=k-1
                assert h*s<=Q*r
                for l,A,j in geo:
                    t=(U&A).bit_count()
                    assert h*t<=k*r*((l+m-1)//m)
                    assert h*(z-t)<=k*r*(Q-j)
                    rc+=1
                if n<=13 or (n<=16 and Q<=4):
                    for i,count in enumerate(cover(U,n,m),1):
                        assert z*i<=Q*count and h*count<=k*r*i
                        cc+=1
                alpha=F(h*s,Q*r)
                if k not in best or alpha>best[k][0]:
                    best[k]=(alpha,n,Q,s,r,U)
                if n<=10:
                    for S in range(1<<n):
                        for d in range(1,n+1):
                            J=(S&~(S<<d)).bit_count()
                            assert h*(S&U).bit_count()*m<=k*r*(S.bit_count()+J*m)
                            mc+=1
print('matching factorizations',fc,'row bounds',rc,'cover optima',cc,'run inequalities',mc)
print('best ratios: k -> ratio, n, Q, labels, base rank, mask',best)
