from itertools import product

def second(values):
    return [a-2*b+c for a,b,c in zip(values,values[1:],values[2:])]

def check(k,p,m):
    T=16*(sum(p**j for j in range(2,k))+102)
    seen={}
    count=0
    for u in range(p):
        for v in range(1,p):
            labels=[(u+v*s)%p for s in range(k)]
            lead=second([8**i for i in labels])
            for z in product(range(m),repeat=k-2):
                rows=[i+p*(T*m*8**i+sum(c*i**j for j,c in enumerate(z,2))) for i in labels]
                data=second(rows)
                assert all(x%p==0 for x in data)
                key=tuple(x//p for x in data)
                assert all(abs(x)>100*m for x in key)
                assert [(2*x+T*m)//(2*T*m) for x in key]==lead
                assert seen.setdefault(min(key,key[::-1]),z)==z
                count+=1
    return count

print(sum(check(*args) for args in [(3,5,8),(4,5,7),(5,7,4),(6,7,3),(7,11,3),(8,11,2)]),'label and vector cases including reversal')
