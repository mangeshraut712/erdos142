from itertools import product
from fractions import Fraction
counts=[0,0]
for k in range(3,8):
    q=2*k+1
    for a,b in product(range(10),repeat=2):
        if (b-a)%(k-1): continue
        for y in range(q):
            for d in range(1,(q-1-y)//(k-1)+1):
                row=[y+i*d+q*(a+i*((b-a)//(k-1))) for i in range(k)]
                assert all(0<=x<10*q for x in row)
                assert len(set(row))==k and len({v-u for u,v in zip(row,row[1:])})==1
                counts[row[1]<row[0]]+=1
    # Small box with quotient digits 0 or k-1 at the source.
    Y=range(k+1)
    z=[(k-1)*(i%2) for i in Y]
    rows=[]
    for j in (0,1):
        r=tuple(z[j]+i*((z[j+k-1]-z[j])//(k-1)) for i in range(k))
        if r!=tuple(z[j:j+k]): rows.append((j,r))
    total=0
    for assignment in product(range(k),repeat=k+1):
        total+=sum(assignment[j:j+k]==r for j,r in rows)
    assert Fraction(total,k**(k+1))==Fraction(len(rows),k**k)
print('increasing and decreasing lifts',*counts,'expectations verified for k=3 through 7')
