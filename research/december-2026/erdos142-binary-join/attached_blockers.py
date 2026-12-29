from itertools import combinations
count=0
for b,a,c in combinations(range(101),3):
 h=a+c-2*b
 u,v,w=2*a-b,2*c-b,2*c-a
 assert u+v==2*b+2*h and 4*u+w==5*a+2*h and 3*v-2*w==b+2*h
 count+=1
print(count,'ordered triples checked')
