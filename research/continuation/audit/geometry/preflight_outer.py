import lower as old,inspect
import new_profile as prof
from precise_cost import evaluate
import numpy as np
cache=np.load('replay/outer.npz')
old.NODES=prof.KNOTS
old.extra_cells=lambda:(cache['w'],int(cache['u']),int(cache['v']))
saved_charge=old.charge
def charged(X=None):
    saved_charge(X)
    if X is not None:
        t=np.arange(40,61,dtype=np.int64)[:,None]*10
        s=np.arange(120,451,dtype=np.int64)[None,:]
        B=278692*10**6 + (1404124*s-75628*t)*1000 + 396183*s*s-50737*s*t+1743*t*t
        gap=(B-1000*X[140:161,120:451]).min()
        print('majorant min',gap,flush=True)
        assert gap>10**6
    return evaluate(old.RATE)[0]
old.charge=charged
s=inspect.getsource(old.check).replace('r+=gain-loss','r+=gain-loss+EXTRA').replace('assert min(gaps[:2])>=420 and gaps[2]>=320, gaps','print("margins",gaps,"rate",RATE,"gain",gain,"loss",loss,flush=True)')
exec(s,vars(old))
for r,c in [(560678,2500),(560679,2500),(560679,7000)]:
    old.RATE,old.EXTRA=r,c
    try: print(old.check(),flush=True)
    except AssertionError as err:print('failure',err,flush=True)
