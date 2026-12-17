import lower,inspect,os,numpy as np
from pathlib import Path
cache=np.load('replay/state.npz')
def scan(gains,rate):
    lower.RATE=rate
    d=vars(lower).copy()
    d.update(dict(RATE=rate,extra_cells=lambda:(cache['weights'],37701609230,1651143871)))
    script=inspect.getsource(lower.check).replace('r+=gain-loss',f'r+=gain-loss+{gains}').replace('assert min(gaps[:2])>=420 and gaps[2]>=320, gaps','print("margins",gaps,"rate",RATE,flush=True)')
    exec(script,d)
    out=d['check']()
for i,rate in [(2500,560675),(3500,560675),(5400,560675),(6100,560676),(8500,560676),(13000,560677)]:
    print('gain',i,flush=True)
    scan(i,rate)
