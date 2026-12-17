"""Private one-pass comparison of volume ledger and both rate choices.
Read only stored witness integers. All pass/fail tests use rational arithmetic.
"""
from pathlib import Path
import hashlib, json
from fractions import Fraction as Q
from math import isqrt
p = Path(__file__).resolve().parents[2]
wfile=p/'audit/geometry/rim_witness.json'
assert hashlib.sha256(wfile.read_bytes()).hexdigest()=='3f1b8568fb73fa1739c899e67957133cf6809aee70d630d3b00daac724d567a6'
W=json.loads(wfile.read_bytes())['witness']
S=10**9
lam=Q(562123,10**6)
R=W['R']
M=W['M']
assert M==R//lam
assert W['node_margins']==[743,830,902]
assert max(W['density'])<230000 and len(W['density'])==443
assert W['X'][0]>230000000
assert M<=1440000000 and W['Z'][1]<=1440000000
assert W['extra_margin_term']+W['zstrip_floor']+3*W['single_floor']<1200000

def log_bounds(x):
    z=(x-1)/(x+1)
    assert 0<z<1
    lo=2*sum(z**i/i for i in range(1,41,2))
    return lo,lo+2*z**41/(41*(1-z*z))

def bracket(s,t):
    m=10**12
    a=isqrt(int(m*m*s))
    assert Q(a,m)**2<s<=t<Q(a+1,m)**2
    return f'{a//m}.{a%m:012}', f'{(a+1)//m}.{(a+1)%m:012}'

def coeff(rate):
    a,b=log_bounds(1/rate)
    l,u=log_bounds(Q(2))
    return dict(natural=bracket(8*a,8*b), base2=bracket(8*a/u,8*b/l))

def ledger(mu):
    assert lam<mu<Q('.563')
    assert Q(R,S)/mu>Q('1.420')
    assert 4*mu**3>Q('.710')
    assert Q(R,S)>4*mu**2*Q('.230')
    assert 32**(-Q(10))>3*S*Q(1,10**28)
    assert Q(1420,1000)*S<=R/mu<=M
    x=mu-lam
    free=M*x/mu
    assert M-R/mu<=free
    cells=6*S*x/(64*lam*mu)
    target=2*S*x
    band=20*Q(2,10**12)*2*S*8
    trim=Q(1,2)
    # Include the spare 2S/(8*lambda*mu) per rate step used in
    # rim_cert.py's loss envelope, even though the new integral omits it.
    spare=2*S*x/(8*lam*mu)
    cost=free+cells+target+band+spare
    before=min(Q(743)-Q(6475,16)-trim, Q(902)-270)
    reserve=before-cost
    assert reserve>100
    assert cost < (10 if x==Q(1,S) else 230)
    data=dict(mu=mu, free=free, cells=cells, target=target, band=band,
              spare=spare, total=cost, before=before, reserve=reserve,
              R_normalized=Q(R,S)/mu, denominator=4*mu**3)
    return {**{k:str(v) for k,v in data.items()}, 'coefficients':coeff(mu)}

if __name__=='__main__':
    a,b=log_bounds(1/lam)
    assert Q('2.1466897154')**2 < 8*a <= 8*b < Q('2.1466897155')**2
    orig,alt=ledger(lam+Q(1,S)),ledger(lam+Q(40,S))
    l,u=log_bounds(Q(2))
    assert 8*log_bounds(1/(lam+Q(1,S)))[0]>Q('2.578437')**2*u
    assert 8*log_bounds(1/(lam+Q(40,S)))[1]<Q('2.578437')**2*l
    print(json.dumps(dict(stated=coeff(lam),original=orig,alternative=alt),indent=2))
