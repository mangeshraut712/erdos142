from fractions import Fraction
from itertools import combinations
assert __debug__
N=22
for k in range(3,7):
    h=k-1
    ends=[[] for n in range(N)]
    for z in range(N):
        for d in range(1,z//h+1):
            ends[z].append(sum(1<<(z-j*d) for j in range(1,k)))
    # partial induced sets include isolates that may become labelled later.
    M=[0]*(N+1);R=[0]*(N+1);W=[0]*(N+1)
    count=[0,0,0]
    def dfs(start,U,covered,s):
        if s==0:R[start]=max(R[start],U.bit_count())
        if U==covered and s:
            count[0]+=1
            if M[start]<s:M[start]=s;W[start]=U
        for z in range(start,N):
            E=0
            for mask in ends[z]:
                if U&mask==mask:
                    if E or covered&mask:break
                    E=mask
            else:
                dfs(z+1,U|(1<<z),covered|(E|(1<<z) if E else 0),s+bool(E))
    dfs(0,0,0,0)
    for n in range(1,N+1):
        if M[n-1]>M[n]:M[n]=M[n-1];W[n]=W[n-1]
        R[n]=max(R[n],R[n-1])
        assert h*M[n]<=R[n]
    for n in range(1,14):
        edges=[mask|(1<<z) for z in range(n) for mask in ends[z]]
        rr=mm=0
        for U in range(1<<n):
            labels=[e for e in edges if U&e==e]
            if not labels:rr=max(rr,U.bit_count())
            if k*len(labels)==U.bit_count() and all(not a&b for a,b in combinations(labels,2)):
                mm=max(mm,len(labels))
        assert (rr,mm)==(R[n],M[n])
    peaks={}
    for q in range(2,N+1):
        for m in range(1,N//q+1):
            alpha=Fraction(h*M[q*m],q*R[m])
            assert alpha<=1
            peaks[q]=max(peaks.get(q,(0,0)),(alpha,m))
            for j in range(1,q):
                bound=max(0,k*alpha-h-Fraction(j,q))
                assert h*M[j*m]>=j*R[m]*bound
                for n in range(j*m,(j+1)*m):
                    assert Fraction(h*M[n],R[n])>=Fraction(j,j+1)*bound
                    count[1]+=1
    print(k,'induced sets, checks',count[:2],'r',R,'M',M)
    for q in (2,3,4,5,6):
        a,m=peaks[q]
        print('Q',q,'max',a,'m',m,'witness',[i for i in range(q*m) if W[q*m]>>i&1])
