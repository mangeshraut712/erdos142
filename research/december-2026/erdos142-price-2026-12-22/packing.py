"""Build primal and dual witnesses. SciPy only proposes solutions.
All objective and feasibility checks below are exact integral inequalities."""
from pressure import *
import sys
def solve(n,G,v,q,val):
    import numpy as np
    from scipy.optimize import linprog
    A=np.array([[g>>i&1 for g in G] for i in range(n)])
    res=linprog(-np.ones(len(G)),A_ub=A,b_ub=[float(v)]*n,bounds=(0,float(q-1)),method='highs')
    if not res.success:raise RuntimeError(res.message)
    # A floor keeps every capacity valid. If needed use small rationals.
    for den in (10**9*q.denominator*v.denominator,10**10,0):
        if den:
            x=[int(round(float(t)*den)) if abs(float(t)*den-round(float(t)*den))<0.002 else int(math.floor(float(t)*den)) for t in res.x]
            y=[max(0,math.floor(-float(t)*den)) for t in res.ineqlin.marginals]
            if den==10**10:
                x=[max(0,min(int((q-1)*den),int(float(t)*den)-2)) for t in res.x]
        else:
            a=[Q(float(t)).limit_denominator(10**7) for t in res.x]
            b=[Q(-float(t)).limit_denominator(10**7) for t in res.ineqlin.marginals]
            den=math.lcm(*(t.denominator for t in a+b))
            x=[int(t*den) for t in a];y=[int(t*den) for t in b]
        try:check(n,G,v,q,val,den,x,y)
        except AssertionError:continue
        return den,x,y
    raise RuntimeError((n,v,q,val))
def check(n,G,v,q,val,den,x,y):
    assert den>0 and len(x)==len(G) and len(y)==n and min(x+y)>=0
    assert max(x)<=(q-1)*den
    load=[0]*n;slack=0
    for g,count in zip(G,x):
        s=den
        while g:
            h=g&-g;i=h.bit_length()-1
            load[i]+=count;s-=y[i];g-=h
        slack+=max(0,s)
    assert max(load)<=v*den
    lower=Q(sum(x),den)
    upper=Q(v*sum(y)+(q-1)*slack,den)
    assert val<=lower<=upper<=lower+Q(1,100000)
    return lower,upper
def key(n,m,B,v):return str((n,m,B,v.numerator,v.denominator))
def run(k,make=False):
    import json
    f=Path(f'pack{k}.jsonl')
    cert={}
    if f.exists():
        for s in f.read_text().splitlines():
            idx,t=json.loads(s)
            assert idx not in cert
            cert[idx]=t
    N=max(data(k))
    out=Counter()
    for n,m,B,G,v,q,val,uniform in gen(k,N):
        idx=key(n,m,B,v)
        if idx not in cert:
            if not make:raise RuntimeError(('missing',idx))
            cert[idx]=solve(n,G,v,q,val)
            with f.open('a') as sink:print(json.dumps([idx,cert[idx]],separators=(',',':')),file=sink)
        low,high=check(n,G,v,q,val,*cert[idx])
        assert high>=uniform
        out['total']+=1;out['nonuniform required']+=int(val>uniform)
        out['optimal above uniform']+=int(low>uniform)
        out['equality certified']+=int(low==high)
        out['drop attained']+=int(low==high==val)
    print('k,N,certs',k,N,dict(out),flush=True)
if __name__=='__main__':
 for k in range(3,8):run(k,'--make' in sys.argv)

