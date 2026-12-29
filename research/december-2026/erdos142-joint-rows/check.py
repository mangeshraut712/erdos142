from math import exp, log, log1p, sqrt
from fractions import Fraction as Q
from collections import Counter
count=Counter()
for J in (2,3,5,8,16):
    L=J*J
    lam=0.1
    def soft(x):
        return max(x,0)+log1p(exp(-abs(x)))
    def W(x):
        return 1+lam*(soft(x/J)/soft(L/J)+exp((x-L)/J))
    for x in (0.1,1,2,L/2,L,2*L):
        beta=lam*(1/((1+exp(-x/J))*soft(L/J))+exp((x-L)/J))/(J*W(x))
        for j in range(501):
            z=j*(x+4)/500
            c=(1-exp(-.5))*lam/(4*(1+2*lam))
            assert W(x)/W(x-z)+1e-12>=1+beta*(1-exp(-z))+c*max(0,min(z,x)-1)/L
            count['analytic_float']+=1
for k in range(3,6):
    edges=[0]
    for N in range(1,15):
        masks=[sum(1<<(N-1-i*d) for i in range(1,k)) for d in range(1,(N-1)//(k-1)+1)]
        edges += [e+sum(s&m==m for m in masks) for s,e in enumerate(edges)]
        for v in (2,3,5,8):
            best=max(v*s.bit_count()-e for s,e in enumerate(edges))
            for s,e in enumerate(edges):
                m=s.bit_count()
                if not e or v*m-e!=best:continue
                count['optimizers']+=1
                for q in range(2,min(5,N)+1):
                    n=(N+q-1)//q
                    for blocks in ([range(i,N,q) for i in range(q)],
                                   [range(i*N//q,(i+1)*N//q) for i in range(q)]):
                        pi=total=sites=0
                        for block in blocks:
                            assert len(block)<=n
                            mask=sum(1<<i for i in block)
                            mi=(mask&s).bit_count()
                            ei=edges[mask&s]
                            a,p=Q(mi,m),Q(ei,e)
                            pi+=p
                            sites+=a
                            val=Q(mi*v-ei,best)
                            assert val==a+Q(e,best)*(a-p)
                            total+=val
                            if 0<p<a:
                                t=v*p/a
                                assert mi-ei/t==a*Q(best,v)
                                count['reprice']+=1
                            if not p and a:
                                assert mi>=a*Q(best,v)
                                count['empty_edge_row']+=1
                        assert sites==1 and pi<=1 and total==1+Q(e,best)*(1-pi)
                        count['partitions']+=1
print(dict(count))
