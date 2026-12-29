from itertools import combinations
from math import gcd
forward=reverse=short=0
for k in range(3,7):
 for h in [5,7,9,11,13]:
    # A subset of one complete residue interval
    A=[]
    for x in range(h):
        if not any(all(x-i*d in A for i in range(1,k)) for d in range(1,x+1)):A.append(x)
    V={2*x+i*h for x in A for i in [0,1]}
    words=[]
    for a,b in combinations(sorted(V),2):
        P=[a+i*(b-a) for i in range(k)]
        if set(P)<=V: words.append((b-a,[(p-(p%2)*h)//2 for p in P]))
    for v in range(h):
        if gcd(v,h)!=1:continue
        T=3*h
        for c in range(T):
            r={x:((6*v+4)*x+c)%T for x in A}
            f={x:(4*x+c-r[x])//3 for x in A if not h<=r[x]<2*h}
            assert len(set(f.values()))==len(f)
            inv={a:x for x,a in f.items()}
            for a,b in combinations(sorted(inv),2):
                P=[a+i*(b-a) for i in range(k)]
                if set(P)<=inv.keys():
                    X=[inv[p] for p in P]
                    assert any(X==Y or X==Y[::-1] for d,Y in words)
                    reverse+=1
        for d,X in words:
            w=((3*v+2)*d)%T
            w=min(w,T-w)
            pred=max(0,h-(k-1)*w)
            count=0
            for c in range(T):
                R=[((6*v+4)*x+c)%T for x in X]
                F=[4*x+c-r for x,r in zip(X,R)]
                count+=all(not h<=r<2*h for r in R) and len(set(b-a for a,b in zip(F,F[1:])))==1
            assert count==pred,(d,X,k,h,v,count,pred)
            forward+=1
            short+=d<h and count>0
print(forward,reverse,short)
