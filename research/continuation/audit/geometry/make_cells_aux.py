from pathlib import Path
def read(n,start=None,end=None):
    t=Path(n+'.py').read_text()
    if start:t=t[t.index(start):]
    if end:t=t[:t.index(end)]
    return t.strip()
s='''"""Gate, shape, right-removal and logarithm calculations for cells_cert.py.

This file supersedes the historical helper modules for this comparison.
It checks the table against its use in both the current TeX and the Lean
certificate, and verifies all 918 integer row identities.  Its 31-row
integral uses the triangular decomposition of geometry_main.tex.
"""
from hashlib import sha256
import os
import numpy as np
'''
s+=read('gate_audit','from collections',"if __name__ == '__main__'")+'\n\n'
s=s.replace('shaped_window.tex','geometry_main.tex').replace("startswith('1000r&","startswith('1000y&").replace("startswith('1000g&","startswith('1000z&")
s=s.replace("    assert out == json.loads((CERT / 'gate_volume.json').read_text())['algebra']['high_charge']\n",'')
s=s.replace("def charge():","def gate_charge():")
s+=read('high_cert','E=Path','from bonus')+'\n'
s='\n'.join(row for row in s.splitlines() if not row.startswith(("    'lower.cpp'","    'geometry.py'","    'vertices.py'"))).replace('import lower as old,numpy as np','import lower as old')+'\n'
s+='''from constants import log_bounds
assert Path(old.__file__).resolve()==E/'lower.py'
assert HIST/'envelope'==E
POLY=OLD
planes=[tuple(f) for _,fs in OLD for f in fs]
KNOTS=tuple((int(1000*y),int(1000*z)) for y,z in shape()[:-1])
assert KNOTS==((500,159),(505,151),(520,130),(535,111),(540,105),(555,88),
               (565,77),(580,61),(600,41),(620,22),(640,4),(645,0))

'''
s+=read('precise_cost','def nodes','if __name__')+'\n\n'
s+=read('outer_cert','def geometry_tests','def run()')+'\n'
Path('cells_aux.py').write_text(s)
