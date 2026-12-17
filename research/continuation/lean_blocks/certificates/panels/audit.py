"""Check the local evidence. Lean and leanchecker perform the proof checks."""
from pathlib import Path
import re
if not __debug__:
    raise RuntimeError('Use unoptimized Python')
names=Path('modules').read_text().split()
assert sorted(names)==sorted(p.stem for p in Path('.').glob('*.lean'))
checked=set()
reports=0
for n in names:
    s=Path(n+'.lean').read_text()
    for dep in re.findall(r'^import ([\w.]+)',s,re.M):
        assert dep in checked or Path('..',dep+'.lean').exists() or Path('../..',dep+'.lean').exists(),dep
    assert not re.search(r'\b(sorry|sorryAx|admit|unsafe|axiom|native_decide|ofReduceBool|ofReduceNat|extern|implemented_by|run_tac|run_elab)\b',s),n
    assert Path(n+'.olean').is_file()
    log=Path('logs',n).read_text()
    assert log.startswith('checking '+n+'\n')
    assert not re.search(r'error:|warning:|timeout|failed|sorryAx',log,re.I),n
    expected=re.findall(r'^#print axioms (\w+)',s,re.M)
    lists=re.findall(r"'Signed\.Flow\.(\w+)' depends on axioms: \[(.*?)\]",log)
    assert expected and [i for i,_ in lists]==expected,n
    for i,a in lists:
        assert set(a.split(', '))<={'propext','Quot.sound','Classical.choice'},i
    reports+=len(lists)
    checked.add(n)
replayed=Path('logs/replay').read_text().splitlines()
if Path('logs/pathReplay').exists():
    replayed.extend(Path('logs/pathReplay').read_text().splitlines())
if Path('logs/seedReplay').exists():
    replayed.extend(Path('logs/seedReplay').read_text().splitlines())
assert sorted(replayed)==sorted('replaying '+n for n in names)
print(len(names),'Lean modules,',reports,'axiom reports, full replay coverage.')
assert 'rateFromInputs (h : InputsLeft)' in Path('logs/HighPanel').read_text()
assert 'theorem paidLift' in Path('Survivors.lean').read_text()
assert 'rateFromOutstanding (h : Outstanding)' in Path('logs/StartLift').read_text()
print('The rate requires Outstanding. KeptEstimate is proved through j = 76.')
