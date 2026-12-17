"""Closed rational upper bound for one clipped piece of the final high floor."""
from fractions import Fraction as F
import json,sys
assert __debug__
a,b=F('.0915'),F('.436')/F('1.414')
A,K,T=F('.055'),F('.28'),F('.65')
knots=[a,a+A/K,b,b+A/(T*F('1.414'))]
def D(v):return max(F(0),F('1.414')*v-F('.436'))
def rho(v):return A-T*D(v)
def width(v):return min(v-a,rho(v)/K)
def compare(v,z):return F('.29')-F('.07')*v+F('1.56')*z
def section(v):
    w,l=width(v),rho(v)
    return w*((l-K*w/2)*compare(v,D(v))+F('.78')*(l*l-K*w*l+(K*w)**2/3))
def simpson(f,lo,hi):
    return (hi-lo)*(f(lo)+4*f((lo+hi)/2)+f(hi))/6

# Second computation. Perform the two innermost integrations anew on
# the scaled square and use the 3/8 formula (cubic exactness) on each axis.
def rule(f,lo,hi):
    return (hi-lo)*(f(lo)+3*f((2*lo+hi)/3)+3*f((lo+2*hi)/3)+f(hi))/8
def section2(v):
    def at(d):return rule(lambda z:compare(v,z),D(v),D(v)+max(0,rho(v)-K*d))
    return rule(at,F(0),width(v))
def charge(rate):
    assert knots==sorted(knots) and F('.09')<a<knots[-1]<F('.37')
    vals=[]
    for i,j in zip(knots,knots[1:]):
        for v in (i,j):
            assert 0<=D(v)+rho(v)<=F('.085')
            assert 0<=rho(v)<=A and 0<=width(v)<=v-a
            assert (width(v)==v-a)==(v<=knots[1])
            assert compare(v,0)>0
        val=simpson(section,i,j)
        assert rule(section2,i,j)==val and val>0
        vals.append(val)
    cost=sum(vals)*10**9/(32*F(rate,10**6)*F('1.169'))
    return {'intervals':[str(z) for z in knots],'integrals':[str(z) for z in vals],
            'cost':str(cost),'ceiling':-(-cost//1)}
if __name__=='__main__':print(json.dumps(charge(int(sys.argv[1])),sort_keys=True,indent=2))
