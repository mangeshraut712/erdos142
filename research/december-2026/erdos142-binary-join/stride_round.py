from itertools import product
from math import exp
cases=0
for k in range(3,15):
    gaps=range(1,(k+1)//2,2)
    S=sum(k-2*a for a in gaps)
    for t in range(k-1):
        n=k+t
        m=[sum(a<=min(i,n-1-i) for a in gaps) for i in range(n)]
        E=sum(min(t,a) for a in gaps)
        assert 4*E>=t*len(gaps)
        assert min(sum(m[j:j+k]) for j in range(t+1))==S+E
        for lam in (0.1,1,2,5,10):
            # Probability of a surviving window by a trailing unhit length DP.
            dp=[1.]+[0.]*(k-1)
            fail=0
            for c in m:
                q=exp(-lam*c/S)
                fail+=q*dp[-1]
                dp=[sum(dp)*(1-q)]+[x*q for x in dp[:-1]]
            assert fail<=exp(-lam)*(1+lam*t*len(gaps)/S)*exp(-lam*E/S)+1e-12
            cases+=1
print(cases,'run survival bounds passed')
