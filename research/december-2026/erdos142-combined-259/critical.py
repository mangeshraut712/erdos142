from verify import *
for name in ['triple.log','four.log']:
    data,bounds=completed('sample/'+name)
    for k,n,q,mask,ni,nx,prices in data:
        A=[x for x in range(n) if mask>>x&1]
        I,X,F,*H=families(A,n,k,q)
        two=[]
        for t in [1,3,5]:
            L=[e for e in F if e[0]!=t]
            cost=mip(L)
            if len(L)<=20:assert dp(L)==cost
            two.append(cost)
        score=min(6*min(prices[3:]),3*min(two),2*prices[2])
        print(k,n,q,mask,len(A),*prices[3:],*two,prices[2],score,flush=True)
