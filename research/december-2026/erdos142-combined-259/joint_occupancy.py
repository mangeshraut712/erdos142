from verify import *
for path in ['triple.log','four.log']:
    buckets=defaultdict(list)
    for k,n,q,mask,ni,nx,prices in completed(path)[0]:
        A=tuple(i for i in range(n) if mask>>i&1)
        residues=tuple(sorted(x%(2*q) for x in A))
        clip=tuple(sum(2*x+q*t>=2*n for x in A) for t in (1,3,5))
        buckets[n,q,residues,clip,tuple(prices[3:])].append((A,prices))
    top=-1
    for (n,q,r,b,l),data in buckets.items():
        if len(data)<2:continue
        for (A,pa),(B,pb) in combinations(data,2):
            for s in range(1,min(l)+1):
                if (pa[2]<3*s)==(pb[2]<3*s):continue
                if max(pa[2],pb[2])<3*s: continue
                score=2*(pa[:2]==pb[:2])+int(pa[0]==pb[0])+int(pa[1]==pb[1])
                if score<=top:continue
                vals=[]
                for C,pc in [(A,pa),(B,pb)]:
                    I,X,F,*_=families(C,n,k,q)
                    pairs=[mip([e for e in F if e[0]!=t]) for t in [1,3,5]]
                    vals.append((min(3*s,pc[2],s+min(pairs)),pairs))
                if (vals[0][0]<3*s)!=(vals[1][0]<3*s):
                    top=score
                    print('found',score,k,n,q,r,b,l,s,A,pa,B,pb,vals,flush=True)
