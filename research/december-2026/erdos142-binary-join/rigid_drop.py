from itertools import combinations
count=0
for k in range(3,41):
    rows=[]
    for i,j in combinations(range(k),2):
        rows.append((j-i,[max(0,j-1-s)-max(0,i-1-s) for s in range(k-2)]))
    for (a,u),(b,v) in combinations(rows,2):
        w=[b*x-a*y for x,y in zip(u,v)]
        assert any(w) and max(map(abs,w))<=2*k*k
        count+=1
print(count,'secant comparisons checked')
