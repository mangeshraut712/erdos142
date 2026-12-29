from itertools import permutations, combinations
count=0
for n in range(4,9):
    for a in permutations(range(n)):
        if any(a[i]==i for i in range(n)): continue
        # C vertices i, D labels i on (i,i+1), H edge (i-1,i) centered at a[i].
        for i in range(n):
            j=a[i]
            if j in ((i-1)%n,(i+1)%n) and a[j]!=i: continue
            if n==4 and (j-i)%n==2: continue
            labels={(i-1)%n,i,(j-1)%n,j}
            assert any(all(a[r] in (i,j) for r in range(n) if r in L and (r-1)%n in L)
                       for L in combinations(labels,3))
            count+=1
x=[0,1]
for i in range(15):
    x.append(3*x[-2]-2*x[-1])
    assert x[-1]-x[-2]==-3*(x[-2]-x[-3])
assert len(set(x))==len(x)
print(count,'local exchange cases and',len(x)-2,'recurrence steps')
