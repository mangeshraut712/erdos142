from itertools import combinations
def arcs(c):
    s=set(c)
    for x in c:
        for y in c:
            if (x-y)%3!=1:continue
            for z in (2*x-y+3,2*y-x-3):
                if z in s:yield x,y,z
def build(a,opts,n):
    if len(a)==n:
        edges=list(arcs(a))
        if len(edges)<n:return
        if len({x for x,y,z in edges})<n:return
        def go(i,seen):
            if i==n:return []
            for x,y,z in edges:
                if x==a[i] and y not in seen:
                    r=go(i+1,seen|{y})
                    if r is not None:return [(x,y,z)]+r
        r=go(0,set())
        if r:print(a,r);exit()
        return
    while opts:
        x=(opts&-opts).bit_length()-1
        opts&=opts-1
        if x+3*(n-len(a)-1)>M:return
        if sum(y%3==x%3 for y in a)>=n//3:continue
        o=opts&(-1<<(x+3))
        for y in a:o&=~(31<<(2*x-y-2))
        build(a+[x],o,n)
for n,M in [(6,110),(9,90),(12,88)]:
    build([0],(1<<(M+1))-8,n)
    print('none',n,M,flush=True)
