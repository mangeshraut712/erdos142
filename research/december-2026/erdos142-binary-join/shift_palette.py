from itertools import product,combinations
M=3
B=4*M
d=2
F=10*d*M*M
Q=F*B**d
G=[F*((t+1)*B**d+x+B*y)+x*x+y*y-7*(t==1)
   for t in (-1,0,1) for x,y in product(range(M),repeat=2)]
C={2*b-a-c for a,b,c in product(G,repeat=3)}
checks=0
for i,j in product(range(M),repeat=2):
    group=[r+F*(i+M*x+B*(j+M*y)) for x,y in product(range(4),repeat=2)
           for r in range((F+7)//8)]
    for a,b in combinations(group,2):
        assert any(t*(a-b) not in C for t in (-2,-1,1,2))
        checks+=1
assert any(all(t*x in C for t in (-2,-1,1,2)) for x in range(1,Q))
print(checks,'same-group pairs checked, unrestricted pair obstruction fails as expected')
