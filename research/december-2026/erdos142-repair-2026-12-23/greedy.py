"""Trial deletion from the full original-plus-signed weighted supports."""
from collections import Counter
from catalog import bits
def greedy(B,cost,E,mode=0):
    Z=0
    while True:
        L=[(x,w) for x,w in E if not x&Z]
        d=Counter()
        for x,w in L:
            for i in bits(x): d[i]+=w
        if not d or max(d.values())<=cost:break
        i=max(d,key=lambda j:(d[j],j if mode else -j))
        Z|=1<<i
    return cost*Z.bit_count()+sum(w for x,w in L),Z

def run():
    from analyze import load,D,val
    from cases import weighted,data
    from fractions import Fraction as F
    from math import lcm
    T={k:max(data(k)) for k in range(3,8)}
    c=Counter()
    cache={}
    for (k,n,t,B,e),r,R in load('range'):
        target=D(k-1).ln()*e
        if val(r)<target:continue
        if (k,n,B) not in cache:cache[k,n,B]={z:(E|L) for z,E,L in weighted(k,n,B,T[k])}
        W=cache[k,n,B][t]
        for j in [1,2]:
            v,y,Z=R[j]
            if val(y)>=target:continue
            H=lcm(v.denominator,*(w.denominator for w in W.values()))
            E=[(x,int(w*H)) for x,w in W.items()]
            def result(mode):
                value,z=greedy(B,int(v*H),E,mode)
                return F(value,H)-e,z
            g,h=result(0),result(1)
            assert min(g,h)[0]>=y
            c[k,j,'possible']+=1
            if val(g[0])<target:c[k,j,'greedy']+=1
            if val(min(g,h)[0])<target:c[k,j,'both']+=1
            if val(g[0])>=target:print('miss',k,n,t,B,e,j,*(str(x) for x in [v,y,Z,g[0],g[1],h[0],h[1]]))
    print(c)
if __name__=='__main__':run()
