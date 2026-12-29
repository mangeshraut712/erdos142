from itertools import combinations,product
from collections import Counter
def test(A):
    R=Counter(x-y for x,y in product(A,repeat=2))
    S=Counter(x+y for x,y in product(A,repeat=2))
    T=Counter(x-3*y for x,y in product(A,repeat=2))
    rows=Counter()
    for d in range(1,max(A)+1,2):
        for x,y in product(A,repeat=2):
            if x+d in A and y+d in A:
                h=d-2*(y-x)
                for i,v in enumerate((d,y-x,x+y+d)):
                    rows[i,v,h]+=1
    for (i,v,h),c in rows.items():
        if i==2:
            assert c<=min(S[v],T[h-v],T[-h-v])
        else:
            d,t=(v,(v-h)//2) if i==0 else (2*v+h,v)
            assert c<=min(R[d],R[t],R[d+t],R[d-t])
    return len(rows)
print(sum(test(set(A)) for n in range(2,11) for A in combinations(range(10),n)),'nonempty signed groups')
