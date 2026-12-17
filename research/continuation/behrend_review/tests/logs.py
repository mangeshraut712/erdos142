"""Uniform rational bounds for the log conversions, without floating-point logs."""
import json
from fractions import Fraction as F
from math import isqrt
assert __debug__
def logrecip(lam):
    a=1-lam
    b=sum(a**m/m for m in range(1,96))
    return b,b+a**96/(96*lam)
d,e=logrecip(F(1,2))
def enc(l,h):
    scale=10**12
    a=isqrt(int(l*scale**2))
    assert F(a,scale)**2 < l <= h < F(a+1,scale)**2
    return [a,a+1]
rates={'private_statement':F('.562123'),'private_first':F('.562123001'),
        'private_audited':F('.56212304'),'public_coarse':F('.58'),'public':F('.580517')}
q=F('2.578437')
out={}
for k,x in rates.items():
    l,h=logrecip(x)
    out[k]=dict(nat12=enc(8*l,8*h),base12=enc(8*l/e,8*h/d))
    assert (8*l>q*q*e if k in ('private_statement','private_first') else 8*h<q*q*d)
assert out['public']['base12'][1]<2505338000000
assert out['public_coarse']['base12'][1]<2507400000000
# Alternative ledger using the unchanged witness. Use deliberately enlarged charges.
x=rates['private_audited']; lam=rates['private_statement']; S=10**9
assert 4*x**3>F('.710') and x<F('.563')
assert F(802533767,S)/x>F('1.42')
assert 1427683562*(x-lam)/x<102
assert 6*S*(x-lam)/(64*lam*x)<12
assert 2*S*(x-lam)==80
assert 2*S*(x-lam)/(8*lam*x)<32
assert 20*F(2,10**12)*2*S*8<1
out['spare']=str(F(743)-F(6475,16)-F(1,2)-(102+12+80+32+1))
print(json.dumps(out,indent=2))
