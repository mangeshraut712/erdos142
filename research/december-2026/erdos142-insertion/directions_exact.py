from itertools import combinations
def free(a):
    return all(2*y-x not in a for x,y in combinations(sorted(a),2))
cases=zero=0
for n in range(3,13):
    A=range(n)
    for g in range(n,0,-1):
        if any(free(set(t)) for t in combinations(A,g)): break
    for h in range(1,n):
        for size in range(1,g+1):
            for t in combinations(range(n-h),size):
                a=set(t)
                b={x+h for x in a}
                if a&b or not free(a): continue
                counts=[]
                for old,new in ((a,b),(b,a)):
                    u={x for x in new if free(old|{x})}
                    e=sum(not free(old|{x,y}) for x,y in combinations(u,2))
                    assert len(u)**2 <= (g-size)*(len(u)+2*e)
                    counts.append(sum((x+y)%2==0 and (x+y)//2 in new for x,y in combinations(old,2)))
                if not any(abs(x+z-2*y)==h for x in a for z in a for y in a):
                    zero+=1
                    m=sum(counts)
                    assert 2*size<=m or (2*size-m)**2<=2*(g-size)*(2*size-m+2*m)
                cases+=1
print(cases,zero)
