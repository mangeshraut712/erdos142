from verify import *
raw=[tuple(map(int,x.split())) for x in open('share.log')]
for path in ['triple.log','four.log']:
    cases,_=completed(path)
    c={(k,n,q,mask):prices for k,n,q,mask,_,_,prices in cases}
    num=0
    for k,n,q,mask,i,x,j,v,a,b in raw:
        key=(k,n,q,mask)
        if key not in c:continue
        s=j//3+1
        if min(a,b,3*min(c[key][3:]))<3*s:continue
        A=[u for u in range(n) if mask>>u&1]
        _,_,F,*_=families(A,n,k,q)
        costs=[dp([e for e in F if e[0]!=h]) if len(F)<=30 else mip([e for e in F if e[0]!=h]) for h in [1,3,5]]
        if min(costs)<2*s:continue
        print(key,A,i,x,j,v,a,b,s,c[key][3:],costs,flush=True)
        num+=1
    print(path,'count',num,flush=True)
