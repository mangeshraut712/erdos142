from collections import defaultdict
def check(Z,k,p):
    groups=defaultdict(set)
    triples=set()
    words=[]
    for d in range(1,(max(Z)-min(Z))//(k-1)+1,2):
        v=1
        while d%(v*p)==0: v*=p
        for z in Z:
            w=tuple(z+i*d for i in range(k))
            if set(w)<=Z:
                words.append(w)
                groups[v].update(w)
                for a in range(1,(k+1)//2,2):
                    for i in range(k-2*a):
                        triples.add((w[i],a*d))
    paid=set()
    for v,X in groups.items():
        paid.update(min(({x for x in X if (x//v)%p==r} for r in range(p)),key=len))
    assert all(paid.intersection(w) for w in words)
    m=min(sum((i>=2*a)+(i+2*a<k) for a in range(1,(k+1)//2,2) if a%p) for i in range(k))
    assert m*sum(map(len,groups.values()))<=2*len(triples)
    assert p*m*len(paid)<=2*len(triples)
    return len(words),len(triples),len(paid),len(groups)
cases=multi=0
for k in range(4,21):
    for p in range(2,k+1):
        if any(p%d==0 for d in range(2,p)): continue
        h=6*k+1
        Y={(h+i-h*((h+i)%2))//2 for i in range(k)}
        Z={2*x+b for x in Y for b in (0,h)}
        assert check(Z,k,p)[:3]==(1,sum(k-2*a for a in range(1,(k+1)//2,2)),k//p)
        for b in range(4):
            Z={x for x in range(121) if (x*x+3*x+b)%17>=b}
            multi+=check(Z,k,p)[3]>1
            cases+=1
print(cases,'general cases',multi,'multiple valuation groups',cases//4,'single-word cases')
