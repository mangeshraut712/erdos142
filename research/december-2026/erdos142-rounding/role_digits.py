"""Enumerate actual arithmetic progressions in the restricted-source example."""
from itertools import product, combinations
from collections import Counter

def check(k,n):
    base=8*k
    width=base**(k*n)
    roles={}
    for i in range(k):
        digits=[(0,) if i==t else (i-t,t-i) for t in range(k)]*n
        for row in product(*digits):
            x=(4*i+1)*width+sum(a*base**j for j,a in enumerate(row))
            assert x not in roles and 0<=x<4*k*width
            roles[x]=i
    degree=Counter()
    count=0
    for x,y in combinations(sorted(roles),2):
        step=y-x
        word=[x+j*step for j in range(k)]
        if all(z in roles for z in word):
            assert [roles[z] for z in word]==list(range(k))
            degree.update(word)
            count+=1
    assert len(roles)==k*2**((k-1)*n)
    assert count==2**(k*n) and len(degree)==len(roles) and set(degree.values())=={2**n}
    print(k,n,len(roles),count,degree[min(roles)])

if __name__=='__main__':
    for k,n in [(3,1),(3,2),(3,3),(4,1),(4,2),(5,1),(6,1),(7,1)]:
        check(k,n)
