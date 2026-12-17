"""Independent rational checks of the last succeeding and first failing seed estimates."""
from fractions import Fraction as F
mu=F(562123001,10**9)
scale=F(802533767,10**28)
def amp(n):
    return F(1,20)*F(33,100)**n
def check(label,n,lower,target):
    for k in (n,n+1):
        a,b=lower(k),target(k)
        if (a>=b)!=(k==n):
            raise ArithmeticError((label,k))
        print(label,'n',k,'estimate meets target',a>=b,'exact ratio',a/b)
check('restricted mass dimension n+3',75,lambda n:F(13,160)*amp(n),lambda n:scale*mu**(n+3))
check('high Z frame n+1',76,lambda n:F(11,25)*amp(n),lambda n:F(1440000000,10**28)*mu**(n+2))
