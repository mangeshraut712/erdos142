# Exploratory preflight. Only the pinned multi-language replay is used in proofs.
import lower as old,inspect
import new_profile as profile
import numpy as np
old.NODES=profile.KNOTS
w,u,v=old.extra_cells()
print('counts',u,v,flush=True)
np.savez('replay/outer.npz',w=w,u=u,v=v)
old.extra_cells=lambda:(w,u,v)
saved_charge=old.charge
def charged(X=None):
    saved_charge(X)
    return profile.charge(profile.KNOTS,old.RATE)
old.charge=charged
s=inspect.getsource(old.check).replace('r+=gain-loss','r+=gain-loss+EXTRA').replace('assert min(gaps[:2])>=420 and gaps[2]>=320, gaps','print("margins",gaps,"rate",RATE,"gain",gain,"loss",loss,flush=True)')
exec(s,vars(old))
for r,c in [(560677,2500),(560678,2500),(560678,5000),(560678,7000)]:
    old.RATE,old.EXTRA=r,c
    try: print(old.check(),flush=True)
    except AssertionError as err:print('failure',err,flush=True)
