from verify import *
def scan():
    table={}
    for path in ['triple.log','four.log']:
        for k,n,_,mask,*_ in completed(path)[0]:
            A=tuple(x for x in range(n) if mask>>x&1)
            for q in range(3,n//2+1,2):
                if k==4 and q%3==0:continue
                key=(k,n,q,tuple(sorted(x%(2*q) for x in A)))
                table.setdefault(key,[]).append(A)
    seen=Counter()
    for (k,n,q,labels),L in table.items():
        if len(L)<2:continue
        inj=len({x%q for x in labels})==len(labels)
        mapping={}
        for A in L:
            W=words(A,2*n,k,q)
            b=sum(2*x+q>=2*n for x in A)
            if len(W)>20:continue
            F=[(1,tuple(sorted(set(w)))) for w in W]
            cost=dp(F)
            if b in mapping and mapping[b][0]!=cost:
                key=k,inj,b==0
                seen[key]+=1
                if seen[key]==1:print('difference',k,n,q,inj,b,labels,mapping[b],(cost,A),flush=True)
            mapping[b]=cost,A
    print(seen)
scan()
