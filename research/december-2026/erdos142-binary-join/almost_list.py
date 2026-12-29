from itertools import combinations
total=0
for m in range(3,15):
    I=range(1,2*m,2)
    for mask in range(1<<m):
        U={a for i,a in enumerate(I) if mask>>i&1}
        targets={j:{2*l-j for l in U if j<l and 2*l-j in U} for j in U}
        triples=[(a,b,c) for a,b,c in combinations(sorted(U),3) if a+c==2*b]
        assert sum(map(len,targets.values()))==len(triples)
        if triples:
            j=max(U,key=lambda i:len(targets[i]))
            assert len(targets[j])*len(U)>=len(triples)
            for a in targets[j]:
                l=(a+j)//2
                assert l in U and all(abs(sign*2*l-j*sign)==a for sign in (-1,1))
        total+=1
print(total,'subsets checked through m=14')
