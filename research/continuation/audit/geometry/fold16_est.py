from fold8 import D,sumset
import json
from collections import Counter
from functools import cache
m=json.load(open("replay/fold8_max.json"))
s=json.load(open("replay/fold8_signatures.json"))
for j in range(16):
    for t in range(65536):
        if t>>j&1:m[t]=max(m[t],m[t^(1<<j)])
@cache
def addr(p,i,j,a,b):
    z=[]
    for l in range(2):
        f=lambda x:x>>l&1
        z.append(f(p)+f(i)+f(j)+2*(f(a)+f(b)))
    return tuple((z[0]>>i&1)+2*(z[1]>>i&1) for i in range(3))
def outside(p,w):
    M=[65535]*4
    for i in D:
        for j in range(i):
            for a in D:
                if not w[i][a]:continue
                for b in D:
                    if not w[j][b]:continue
                    q,k,d=addr(p,i,j,a,b)
                    e=sumset(w[i][a],w[j][b])
                    for h in (1,2,3):
                        if e>>h&1:M[q]&=~(1<<(4*k+(d^h)))
    return sorted(m[M[j]] for j in D if p!=j)
if __name__=='__main__':
 t=Counter()
 for _,n,w in s:
    for p in D:
        a=outside(p,w)
        t[(n+sum(a),n,*a)]+=1
 print(sorted(t.items(),reverse=True)[:20])
