"""Exact error and derivative checks. Decimals interpreted as rationals."""
from fractions import Fraction as F
from gates import knots
assert __debug__
S=10**9;mu=F(562123001,S)
g=497981927
q=F('.563')
assert 4*mu**3>F('.710') and F(802533767,S)>4*mu**2*F('.230')
def jump(s):return (2*F('.9657')*s+F('.9')*s*s)/(4*q)+F(g,2*q*2000*10**6)
hi=jump(F('.108'));lo=jump(F('.067'))/2
assert hi==F(717070727,2252000000)<F('.36')
assert lo==F(631425827,4504000000)<F('.18')
b=F('.01')*((2*F('.9657')+F('1.8')*F('.167'))/(24*q)+1/(12*q))
assert b+F('.23')*F('2.15')**2/6<F('.19')
assert 2*b<F('.008')
assert F('.23')*F('.15')**2/6<F('.0009')
assert F('.18')*S*F('.0025')/4<=460000//4
assert F('1.16')*(F('.396183')/10**6+F('.001743')/10**4)/4<F('1e-6')
s=(F('1.7')*F('1.5')**2+F('.26')*F('1.5'))/2
p=F('1.7')*F('.1')**2/2
profile=(s+F('.19'))*S/8000000+(p+F('.0009'))*S/80000
assert profile==F(6475,16)
for y,z in knots:
    assert F(2000-2*z,y)-F('1.169')<3
    assert F(4000*(1000-z),y*y)<=16
assert F('1.7')*(9+F('1.5')**2)+32<53
scalar=(3*s/4+F(53,32))*S/12000000
print('jumps',hi,lo,'profile debit',profile,'scalar debit',scalar)
assert scalar==F(25895,96)<270
assert F(224000001*2,10**22)<F('1e-12')
assert 2*10**6*(F('1e-9')+F('1e-12'))<1
assert 1/mu**3<6
assert 100*F('2e-12')*2*S*32<13
assert 32**10*3*S<10**28
assert 742-profile-F('.5')-13==F('323.8125')
assert 901-270-13==618
print('posterror margins',742-profile-F('.5')-13,901-270-13)
