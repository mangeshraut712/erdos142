from arc_certificate import phi
import itertools,math
def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c
def power(p,r):
    z=[1]
    for j in range(r):z=mul(z,p)
    return z

def search(D,rx,deg):
    qs=[p for p in sorted(rx)]
    old=2**D+1
    best=[]
    for vec in itertools.product(*(range(rx[q]+1) for q in qs)):
        n=D+1+sum(v*(len(phi(q))-1) for v,q in zip(vec,qs))
        if n>deg:continue
        h=power([-1,1],D+1)
        for q,v in zip(qs,vec):
            h=mul(h,power(phi(q),v))
        m=sum(abs(x) for x in h)//2
        best.append((m,n,vec))
    return sorted(best)
if __name__=='__main__':
 for D,deg in [(2,10),(4,15),(8,27),(16,49),(32,97)]:
    print(D,search(D,{2:D//2+4,3:D//4+2,4:D//5+2,5:2,6:1,7:1,8:1},deg)[:10],flush=True)
