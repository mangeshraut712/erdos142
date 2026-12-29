checks=0
for m in range(1,14):
    I=range(1,2*m,2)
    for j in I:
        outputs={l:{abs(2*l-j),2*l+j}&set(I) for l in I}
        for a in I:
            assert [l for l in I if a in outputs[l]]==[x for x in ((a+j)//2,abs(a-j)//2) if x%2]
        for mask in range(1<<m):
            cheap=[l for i,l in enumerate(I) if mask>>i&1]
            if j not in cheap: continue
            e=m-len(cheap)
            got=len(set().union(*(outputs[l] for l in cheap)))
            assert got>=m-2*e and 3*max(got,e)>=m
            checks+=1
print(checks,'pivot and subset cases through m=13')
