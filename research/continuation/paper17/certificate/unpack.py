from pathlib import Path
from hashlib import sha256
import gzip, array
assert __debug__
data=gzip.decompress(Path('profile.txt.gz').read_bytes())
assert sha256(data).hexdigest()=='c66100c93da1e10d3b763da3a3c18c734adb26a86d039604f8a61b811f6d3659'
rows=data.splitlines()
assert len(rows)==402 and all(len(row.split())==3002 for row in rows)
X=array.array('q',(int(x) for row in rows[:201] for x in row.split()))
assert X.itemsize==8
Path('profile.txt').write_bytes(data)
Path('tmp/profiles').write_bytes(X.tobytes())
print('Profile checked, 402 rows of 3002 integers')
