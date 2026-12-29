"""Search complete progressions of heights with a fixed prime factor.
No old-pair exclusions. All integer costs scaled by 2*v.denominator."""
from stripe import *
def allgrids():
    lo,hi=bounds(2)
    totals=Counter()
    best={}
    for n,m,e,B,iv in allsets(3):
        v=iv[1]
        d,f=2*v.denominator,2*v.numerator
        target=d*e*lo
        E=terms(n,B)[0];G=words(n,B)
        tags={}
        for t in range(1,n):
            raw=len(G[t])*d//2
            if raw<target:continue
            W=Counter({x:d for x in E})
            for x in G[t]:W[x]+=d//2
            ds=Counter()
            for w,q in W.items():
                for i in bits(w):ds[i]+=q
            P=sum(1<<i for i,q in ds.items() if q>f)
            if not P:continue
            M=P.bit_count()
            sigs=[0]*4
            for x,w in W.items():sigs[(x&P).bit_count()]+=w
            # Best uniform random subset of any fixed size.
            fixed=min( f*j+sum(F(comb(M-i,j),comb(M,j))*w for i,w in enumerate(sigs) if w)-d*e for j in range(M+1))
            for p in prime_factors(t):
                sig=measure(t,W,P,f,p)
                gain,den,a=max(profile(M,f,sig,p))
                value=F(raw)-F(gain,den)
                if value>=target:continue
                strict=fixed>d*e*hi
                nonempty=all((next(bits(x))%p)!=list(bits(x))[1]%p for x in W)
                # Limiting continuous phase at rate a/p.
                r=F(a,p)
                continuous=raw-r*(sig[0]+sig[1]+2*sig[2]+3*sig[3]-M*f)+r*r*(sig[2]+F(5,2)*sig[3])
                item=[p,t,a,P,str(F(raw,d)),str(value/d),str(fixed/d),str(continuous/d)]
                tags[t,p]=item
                for name,flag in [('mean',True),('fixed',strict),('large',strict and continuous<target),
                                  ('pure',strict and continuous<target and nonempty)]:
                    if flag:
                        totals[name]+=1
                        rank=(p,n,e)
                        if name not in best or rank>best[name][0]:
                            best[name]=rank,n,B,e,str(v),item
        for t,p in tags:
            if (t-p,p) in tags:continue
            G=[];q=t
            while (q,p) in tags:
                G.append(tags[q,p]);q+=p
            if len(G)<2:continue
            for name,flag in [('run',True),('all',t==p and q>=n),('start',t==p),
                              ('fullEarly',t==p and q-p<=n//2)]:
                if flag:
                    totals[name]+=1
                    rank=(len(G),p,n,e)
                    if name not in best or rank>best[name][0]:
                        best[name]=rank,n,B,e,str(v),G
    print(totals)
    for name,V in best.items():print(name,*V)
if __name__=='__main__':allgrids()
