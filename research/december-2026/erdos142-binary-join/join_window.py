from fractions import Fraction as F
from math import exp,log
cases=0
for k in range(3,6):
 for n in range(2,8):
    N=2*n
    edges=[sum(1<<(x+i*d) for i in range(k)) for d in range(1,N) for x in range(N-(k-1)*d)]
    for row in [(1<<n)-1,sum(1<<i for i in range(0,N,2))]:
        inside=[a for a in edges if a&row in (0,a)]
        costs={}
        for mask in range(1<<N):
            if any(mask&a==a for a in inside):continue
            j=mask.bit_count()
            costs[j]=min(costs.get(j,len(edges)),sum(mask&a==a for a in edges))
        r=max(j for j in costs if costs[j]==0)
        M=max(costs)
        lines=list(costs.items())
        for end in [F(1,2),F(1,4),F(1,10),F(1,100)]:
            c=F(int(10**6*log(1/end)/(1-end)),10**6)
            cuts={F(0),end}
            for i,a in lines:
                for j,b in lines:
                    if a!=b: cuts.add(F(i-j,a-b))
                    if a: cuts.add(F(i-j,c*a))
            cuts=sorted(x for x in cuts if 0<=x<=end)
            I=area=F(0)
            for l,h in zip(cuts,cuts[1:]):
                p=(l+h)/2
                i,a=max(lines,key=lambda z:z[0]-p*z[1])
                j=max(r,i-int(c*p*a))
                I+=(h-l)*costs[j]
                area+=(h-l)*a
            assert area==M-max(i-end*a for i,a in lines)
            assert float(I)*exp(log(1/end)/(1-end))+1e-10>=M-r and I<=area
            cases+=1
print(cases,'exact piecewise integrations passed')
