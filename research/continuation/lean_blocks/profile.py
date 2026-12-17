from pathlib import Path
from hashlib import sha256
assert __debug__
profile=Path('../behrend_review/replay/profile.txt').read_bytes()
assert sha256(profile).hexdigest()=='c66100c93da1e10d3b763da3a3c18c734adb26a86d039604f8a61b811f6d3659'
rows=[list(map(int,line.split())) for line in profile.splitlines()]
assert len(rows)==402 and all(len(row)==3002 for row in rows)
z=rows[201]
assert all(row==z for row in rows[201:])
pr=[0]
for i in range(3001):
    pr.append(pr[-1]+(0 if i==1000 else z[i]+z[i+1]))
def packed(row,w):
    assert all(0<=x<1<<w for x in row)
    return hex(sum(x<<(w*k) for k,x in enumerate(row)))
Path('Profile.lean').write_text('''namespace Signed.Scalar
def zData : Nat := '''+packed(z,32)+'''
def prData : Nat := '''+packed(pr,48)+'''
def Z (i : Nat) : Nat := (zData >>> (32*i)) % 4294967296
def pref (i : Nat) : Nat := (prData >>> (48*i)) % 281474976710656
end Signed.Scalar
''')
print('split',z[1000:1002],'prefix',pr[-1])
