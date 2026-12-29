"""Integer instances of the full W.4 finite optimization."""
from higher import data,hull,witness2,terms,bits,shapes,lcm
def cases(k):
    F=data(k);nmax=max(F)
    for n,L in F.items():
        for j,l,u in hull(L)[1:-1]:
            v=witness2(L,j)
            if not v:continue
            e,B=L[j]
            E=[w for x in bits(B) for h in range(1,(n-1-x)//(k-1)+1) if (w:=sum(1<<(x+a*h) for a in range(k)))&B==w]
            assert e==len(E)
            pairs=[0]*n
            for x in E:
                for i in bits(x):pairs[i]|=x^(1<<i)
            for t in range(1,n):
                G=terms(k,n,t,B,pairs,nmax)
                D=lcm(v.denominator,*(w.denominator for w in G.values()))
                assert not set(E).intersection(G)
                weights=[(x,D) for x in E]+[(x,int(q*D)) for x,q in G.items()]
                assert sum(z for x,z in weights)+n*int(v*D)<2**62
                yield (k,n,t,B,e,int(v*D),D),weights
    shapes.cache_clear()
if __name__=='__main__':
    for k in range(4,8):
        for header,W in cases(k):print(*header,len(W),*(a for pair in W for a in pair))
