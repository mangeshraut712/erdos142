count=0
for m in range(1,17):
    for mask in range(1,1<<m):
        U=[2*i+1 for i in range(m) if mask>>i&1]
        j=max(U)
        targets={abs(2*l-j) for l in U}
        assert len(targets)==len(U)
        assert all(1<=a<=j and a%2 for a in targets)
        assert 2*max(len(targets),m-len(U))>=m
        count+=1
print(count,'nonempty subsets through m=16')
