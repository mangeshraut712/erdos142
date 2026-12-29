"""Integer certificates for the sum of harmonic costs over heights."""
from math import isqrt
S=10**9
limit=16000
spf=list(range(limit+1))
for i in range(2,isqrt(limit)+1):
    if spf[i]==i:
        for j in range(i*i,limit+1,i):
            if spf[j]==j:spf[j]=i
pi=[0]
H=[0]
for j in range(1,limit+1):
    H.append(H[-1]+(S+j-1)//j)
    pi.append(pi[-1]+int(j>=2 and spf[j]==j))
for left,right in [(3,14),(15,99),(100,15999)]:
    worst=(0,0)
    refined=[]
    for k in range(left,right+1):
        a=k//2+(0,1,1,1)[k%4]
        small=max(3,pi[isqrt(k)]+2)
        bound=(small*2+pi[k-1]-pi[k//3])*H[k]
        if bound+a*S>=2*k*S:
            refined.append(k)
            even=sum(k-d for d in range(2,k,2))
            short=range(1,k//3+1,2)
            groups={}
            for d in range(k//3+1,k):
                if d%2:groups[spf[d]]=groups.get(spf[d],0)+k-d
            bound=H[even]+max(H[sum(k-d for d in short)],2*H[sum(short)])+sum(H[j] for j in groups.values())
        total=bound+a*S
        assert total<2*k*S,(k,total)
        if total*worst[1]>=worst[0]*k:worst=(total,k)
    print(left,right,len(refined),max(refined,default=0),worst)
