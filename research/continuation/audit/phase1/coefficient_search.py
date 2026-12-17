from fractions import Fraction
def search(s,M=24,K=8,trace=False):
    G={}
    for m in range(1,M+1):
        for p in range(m+1):
            n=m-p
            for x in range(-n,p+1):
                z=(p,n,x)
                if m==1:
                    G[z]=(s/2,"start")
                    continue
                opts=[(1,"cap")]
                for a in range(p+1):
                    for b in range(n+1):
                        if not 0<a+b<m:continue
                        c=p-a;d=n-b
                        for y in range(-b,a+1):
                            w=x-y
                            if -d<=w<=c:
                                u=(a,b,y);v=(c,d,w)
                                opts.append((G[u][0]+G[v][0],(u,v)))
                                for t in range(1,K+1):
                                    if y+t<=a and -d<=w-t:
                                        r=(a,b,y+t);q=(c,d,w-t)
                                        opts.append((G[u][0]+G[v][0]+G[r][0]+G[q][0]-1,(u,v,r,q)))
                G[z]=min(opts,key=lambda a:a[0])
                if G[z][0]<0:
                    if trace:
                        S=set()
                        def show(a):
                            if a in S:return
                            S.add(a);q,k=G[a]
                            if isinstance(k,tuple):
                                for b in k:show(b)
                            print(a,q,round(float(q),4),k)
                        show(z)
                    return z,G[z][0]
        if trace:
            print(m,[(p,min((round(float(G[p,m-p,x][0]),4),x) for x in range(p-m,p+1))) for p in range(m//2+1)])
    return None
if __name__=='__main__':
    for s in [.555,.567,.57,.58,.59,.595,.60,.61,.62,.635,.65,.66]:
        print(s,search(s,16))
    print(search(Fraction(57,100),16,trace=True))

