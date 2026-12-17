from itertools import combinations
from subprocess import check_output
assert __debug__
def ap(n,k):
    return [frozenset(range(i,i+k*d,d)) for d in range(1,n) for i in range(n-d*(k-1))]
def sites(n,w):
    assert 0<=w<2**n
    return {x for x in range(n) if (w>>x)&1}
def valid(U,E):
    edges=[t for t in E if t<=U]
    return sum(map(len,edges))==len(set().union(*edges)),not edges
limits={int(x):int(y) for x,y in (z.split() for z in open('ranges'))}
R={k:{0:(0,0)} for k in limits}
cases=[]
for line in open('bounds.log'):
    k,n,r,d,w,f=map(int,line.split())
    assert n==len(R[k])
    E=ap(n,k)
    S=sites(n,w);F=sites(n,f)
    assert len(S)==d and valid(S,E)[0] and len(F)==r and valid(F,E)[1]
    R[k][n]=(r,d)
    if n<=13:
        rr=dd=0
        for j in range(n+1):
            for comb in combinations(range(n),j):
                ok,free=valid(set(comb),E)
                if ok:dd=j
                if free:rr=j
        assert (r,d)==(rr,dd)
    cases.extend([(k,n,g,*range(1,n+1)) for g in (d,d+1)])
assert all(len(R[k])==limits[k]+1 for k in limits)
print('verified witnesses',len(cases)//2)
tests=[(k,n,g,*cap) for k,n,g,*cap in cases if n<=19]
replay=check_output(['./certify'],input=''.join(' '.join(map(str,r))+'\n' for r in tests),text=True)
for line,case in zip(replay.splitlines(),tests,strict=True):
    k,n,g,w=map(int,line.split())
    assert (k,n,g)==case[:3] and bool(w)==(g<=R[k][n][1])
    if w:assert w.bit_count()==g and valid(sites(n,w),ap(n,k))[0]
print('unpruned thresholds',len(tests))
upper={k:{n:d for n,(r,d) in D.items()} for k,D in R.items()}
def envelope(k,n):
    a=[0]
    for i in range(1,n+1):
        a.append(min([upper[k].get(i,i)]+[a[j]+a[i-j] for j in range(1,i)]))
    return a
for line,out in zip(open('targets'),open('results'),strict=True):
    k,n,g,*cap=map(int,line.split())
    assert tuple(map(int,out.split()))==(k,n,g,0)
    assert len(cap)==n and cap==sorted(cap)
    assert all(a>=b for a,b in zip(cap,envelope(k,n)[1:]))
    upper[k][n]=g-1
for k,mmax in zip(range(3,11),(22,21,22,20,26,21,24,18)):
    a=envelope(k,3*mmax)
    for m in range(1,mmax+1):
        for q in (2,3):assert a[q*m]<=q*R[k][m][0]
    print(k,mmax)
