from verify import *
def rank(n,k):
    r=[0]
    for l in range(1,n+1):
        def test(B,x):
            if x==l:return len(B)>r[-1]
            if x and len(B)+r[l-x]<=r[-1]:return False
            allowed=all(any(x-j*d not in B for j in range(1,k)) for d in range(1,x//(k-1)+1))
            return (allowed and test(B|{x},x+1)) or test(B,x+1)
        r.append(r[-1]+int(test(set(),0)))
    return r[-1]
def weighted(I,X):
    R=resources(I+X)
    allrows=(1<<len(R))-1
    A=(1<<len(I))-1
    options=set()
    for r in set().union(*R):
        mask=sum(1<<j for j,row in enumerate(R) if r in row)
        a,b=mask&A,mask&~A
        if a:options.add((a,0))
        if b:options.add((b,0))
        if a and b:options.add((mask,1))
    # Pareto pruning for resources with the same or lower price covering a superset.
    options=sorted((f,t) for f,t in options if not any(z<=t and g!=f and g&f==f for g,z in options))
    lists=[[(f,t) for f,t in options if f>>j&1] for j in range(len(R))]
    order=sorted(range(len(R)),key=lambda i:len(lists[i]))
    @lru_cache(None)
    def rec(m):
        if not m:return 0,0
        j=next(i for i in order if m>>i&1)
        choices=[]
        for f,t in lists[j]:
            val,c=rec(m&~f)
            choices.append((val+1,c+t))
        return min(choices)
    ans=rec(allrows)
    out=ans,rec(A)[0],rec(allrows&~A)[0],rec.cache_info().currsize
    rec.cache_clear()
    return out
for k,n,q,mask in [(3,19,3,104499),(3,35,3,27164421201)]:
    A=[i for i in range(n) if mask>>i&1]
    assert all(x+z!=2*y for x,y,z in combinations(A,3))
    assert len(A)==rank(n,k)
    I,X,*_=families(A,n,k,q)
    print(n,A,len(I),len(X),weighted(I,X),flush=True)
