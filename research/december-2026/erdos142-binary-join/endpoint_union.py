from collections import defaultdict
def check(Z,k,p):
    runs=[]
    groups=defaultdict(set)
    ts=set()
    S=sum(k-2*a for a in range(1,(k+1)//2,2))
    for d in range(1,(max(Z)-min(Z))//(k-1)+1,2):
        for z in Z:
            if z-d in Z: continue
            r=1
            while z+r*d in Z:r+=1
            if r>=k:runs.append((d,z,r))
    reuse=0
    for d,z,r in sorted(runs,reverse=True):
        v=1
        while d%(v*p)==0:v*=p
        X=groups[v]
        W={z+j*d for j in range(r)}
        A={(z+j*d,a*d) for a in range(1,(k+1)//2,2) for j in range(r-2*a)}
        c=len(W&X)
        reuse+=c
        beta=2*S%k or k
        assert 2*k*len(A-ts)>=2*S*len(W-X)+beta*c
        ts.update(A)
        X.update(W)
    return reuse
cases=overlap=0
for k in range(4,26):
    p=max(x for x in range(2,k+1) if all(x%i for i in range(2,x)))
    for b in range(9):
        Z={x for x in range(170) if (x*x+b*x+7)%31>=b}
        overlap+=check(Z,k,p)
        cases+=1
print(cases,'families',overlap,'reused site incidences')
