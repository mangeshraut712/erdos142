from math import gcd,factorial
from itertools import combinations
checks=products=0
for m in range(4,26):
    n=5000
    seen=set()
    for q in range((n+2*m-1)//(2*m),n//m+1):
        if gcd(q,factorial(2*m))!=1: continue
        for t in range(-2*m,2*m+1):
            if t:
                assert t*q not in seen
                seen.add(t*q)
                products+=1
        for za,zb in combinations(range(0,2*m,2),2):
            for zx in range(0,2*m,2):
                a,x,b=q*za+1,q*zx+3,q*zb+5
                if max(a,x,b)>=n: continue
                t=(za+zb)//2-zx
                assert -zx<=t<=2*m-zx and a+b==2*(x+t*q) and 0<=x+t*q<n
                checks+=1
print(products,'signed products and',checks,'projected midpoint cases')
