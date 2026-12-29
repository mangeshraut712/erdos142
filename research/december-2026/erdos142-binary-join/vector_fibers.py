from math import gcd
from itertools import product,combinations
count=0
for k,P in [(3,5),(4,5),(5,7)]:
 for q in (1,2,3,4,6,9,12):
  for z in product(range(2),repeat=k-2):
   B=[i+P*(20000*8**i+sum(c*i**j for j,c in enumerate(z,2))) for i in range(P)]
   for a in range(1,P):
    for start in range(P):
     X=[(q*B[start]+j*(q*a+P)-q*B[(start+j*a)%P])//P for j in range(k)]
     for i,j in combinations(range(k),2):
      for l in set(range(k))-{i,j}:
       t=(j-i)*X[l]-(j-l)*X[i]-(l-i)*X[j]
       assert t%q==0 and abs(t)<=3*k*q*max(B)
       assert (j-i)*(X[l]+q//gcd(q,j-i))%q==((j-l)*X[i]+(l-i)*X[j])%q
       count+=1
print(count,'slot constraints checked')
