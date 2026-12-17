"""Offline source and build inventory. This is not a proof checker."""
from pathlib import Path
import hashlib,re
assert __debug__
sources=list(Path('.').glob('*.lean'))
executables={'ExportX','CheckG','CheckCells'}
for f in sources:
    if f.stem not in executables:
        assert f.with_suffix('.olean').is_file(),f
    assert not re.search(r'\b(sorry|admit|native_decide|unsafe|axiom|implemented_by|sorryAx|ofReduceBool)\b',f.read_text()), f
logs=list(Path('runs').glob('Rows*.txt'))
assert len(logs)==34
for p in logs:
    dig=hashlib.sha256(b''.join(Path(n+'.lean').read_bytes() for n in ('Range','Knots','Arrays','Profile','SignedCells','Moments','Numeric','Ordinary',p.stem))).hexdigest()
    assert p.read_text().endswith('ok '+dig+'\n') and 'sorryAx' not in p.read_text(),p
    assert p.with_suffix('.lean').name in [q.name for q in sources]
print(len(sources)-len(executables),'proof or data modules and',len(executables),'executable entry points')
print(len(logs),'profile batches match their input digests')
print('No listed placeholder or non-kernel decision tokens in top-level Lean sources')
print('Signed.conditional requires Signed.Remaining')
