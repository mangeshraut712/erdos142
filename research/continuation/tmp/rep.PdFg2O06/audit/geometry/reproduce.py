# Store old state for exploratory work. The original source remains immutable.
import lower,inspect,os,numpy as np,json
from pathlib import Path
assert __debug__
d=vars(lower).copy()
script=inspect.getsource(lower.check).replace('return dict(strip_sum=',"np.savez('replay/state.npz',X=X,Z=Z,R=R,credit=credit,weights=weights)\n    return dict(strip_sum=")
exec(script,d)
out=d['check']()
assert out==json.loads((Path(os.environ['E'])/'witness.json').read_text())
print('Regenerated old profiles and matched all recorded witness statistics.')
