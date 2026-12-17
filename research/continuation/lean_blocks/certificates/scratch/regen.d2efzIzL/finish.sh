#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
python3 -B - <<'PY'
import hashlib
from pathlib import Path
for a in range(28,400,12):
    name=f'Group{a:03d}'
    digest=hashlib.sha256(b''.join(Path(k+'.lean').read_bytes() for k in ['Fast','Residues','Sums',name])).hexdigest()
    assert Path('logs/'+name+'.ok').read_text()==digest and Path(name+'.olean').is_file(),name
    assert 'does not depend on any axioms' in Path('logs/'+name+'.txt').read_text()
PY
sh run.sh TableProof
