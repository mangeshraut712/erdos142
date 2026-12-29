from collections import Counter
cases=0
for n in range(3,11):
 for k in range(3,7):
    def count(S,N):
        return sum(all(x+i*d in S for i in range(1,k)) for x in S for d in range(1,(N-1-x)//(k-1)+1))
    for mask in range(1,1<<n):
        A={x for x in range(n) if mask>>x&1}
        if count(A,n):continue
        d=Counter(x-y for x in A for y in A)
        E=sum(v*v for v in d.values())
        for W in range(1,n):
            B={x for x in A if x<n-W}
            total=sum(count({2*x for x in A}|{2*x+h for x in B},2*n) for h in range(1,2*W,2))
            m=max(sum(x<=y<x+W for y in A) for x in A)
            assert total<=len(A)**2*m
            if k>=4:assert total<=E
            cases+=1
print(cases,'odd shift sums passed')
