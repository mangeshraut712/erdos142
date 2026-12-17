from itertools import product
def C(j):
 return [sum(v*3**i for i,v in enumerate(w)) for w in product(range(2),repeat=j)]
def build(j,X=[0],Y=[0],q=1):
 return [[tuple(2*(u+q*(5*t+i)) for i in range(3)) for u in A for t in C(j)] for A in (X,Y)]
def test(L,b):
 F,G=L
 G=[tuple(x+b for x in f) for f in G]
 sets=[{x:i for i,f in enumerate(side) for x in f} for side in (F,G)]
 n=len(F);adj=[set() for _ in range(2*n)]; hit=[[set(f) for f in side] for side in (F,G)]
 A=0;coll=0
 for r in (0,1):
    X,Y=sets[r],sets[1-r]
    for x,t in X.items():
        if x in Y:
            coll+=1; hit[r][t]&={x}
            adj[r*n+t].add((1-r)*n+Y[x])
        for y,u in Y.items():
            if x==y:continue
            for z in [2*y-x,2*x-y,(y+x)//2 if (y+x)%2==0 else -100000000]:
                if z not in X or z<x:continue
                v=X[z];A+=1
                hit[r][t]&={x,z};hit[r][v]&={x,z};hit[1-r][u]&={y}
                for a in [t,v]:
                    adj[r*n+a].add((1-r)*n+u)
                    adj[(1-r)*n+u].add(r*n+a)
 un=set(range(2*n));c=[]
 while un:
    q={un.pop()}; d=set()
    while q:
        d|=q
        q=set().union(*(adj[i] for i in q)) & un
        un-=q
    c.append((sum(i<n for i in d),sum(i>=n for i in d)))
 return (A+2*coll)/(2*n),sum(bool(t) for h in hit for t in h),sum(abs(x-y) for x,y in c),len(c)
if __name__=='__main__':
 for j in range(1,6):
    L=build(j)
    R=[(test(L,b),b) for b in range(1+max(L[0])[-1]//5)]
    print(j,min(R),max(R,key=lambda p:p[0][1]),max(R,key=lambda p:p[0][2]),[x for x,b in R[:7]])
