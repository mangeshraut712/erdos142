from itertools import product
q,m=101,3
count=0
for k in range(3,11):
    B=1
    seen={}
    for p in (2,3,5,7):
        if p>=k:break
        for z in product(range(m),repeat=p-1):
            b=[0]+[i+p*(B*m+z[i-1]) for i in range(1,p)]
            if p==2:b[1]=1+2*z[0]
            for a in range(1,p):
                D=q*a+p
                for start in range(p):
                    X=[(q*b[start]+j*D-q*b[(start+j*a)%p])//p for j in range(k)]
                    for x in (X,X[::-1]):
                        gaps=tuple(v-u for u,v in zip(x,x[1:]))
                        span=max(gaps)-min(gaps)
                        assert span%(q)==0
                        assert seen.setdefault(span,p)==p
                        d=x[p]-x[0]
                        off=[0]
                        for gap in gaps:
                            assert (d-p*gap)%q==0
                            off.append(off[-1]+(d-p*gap)//q)
                        assert sorted(set(v-min(off) for v in off))==sorted(b)
                        count+=1
        B=2*(B+1)+1
print(count,'oriented offset recoveries')
