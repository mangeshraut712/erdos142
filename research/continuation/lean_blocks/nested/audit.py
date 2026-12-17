"""Check this private checkpoint's source boundaries and transcripts."""
from pathlib import Path
import re
if not __debug__:
    raise RuntimeError("Run Python without optimization")
groups = [s.split() for s in Path('modules').read_text().splitlines()]
names = sum(groups, [])
assert len(set(names)) == len(names) == 22
assert set(names) == {p.stem for p in Path('.').glob('*.lean')}
docs = {}
deps = {}
count = 0
for name in names:
    path = Path(name+'.lean')
    src = path.read_text()
    assert path.with_suffix('.olean').is_file()
    assert not re.search(r'\b(sorry|admit|axiom|unsafe|native_decide|implemented_by|extern|run_tac|sorryAx|ofReduceBool|ofReduceNat)\b', src)
    for k in re.findall(r'^import (\w+)',src,re.M):
        assert k in docs or (Path('..')/(k+'.lean')).exists(), (name,k)
        assert k not in names or k in docs
    docs[name] = src
    log = path.with_suffix('.log').read_text()
    assert log.startswith('checking '+name+'\n')
    assert not re.search(r'error|sorryAx|warning:|failed|timeout',log,re.I)
    reports = re.findall(r"'Signed.Step.(\w+)' depends on axioms: \[(.*?)\]",log)
    assert reports
    assert {r[0] for r in reports} == set(re.findall(r'^#print axioms (\w+)',src,re.M))
    for theorem, ax in reports:
        deps[theorem] = set(ax.split(', '))
        assert deps[theorem] <= {'propext','Classical.choice','Quot.sound'}
        count += 1
for name in ['directCredit','tableCredit','creditFromCheck','initialIntegral','initialCredit','exactCheck','lowInitial']:
    assert name in deps
assert '(check : valid (compute 886) = true)' in Path('ProgramBridge.log').read_text()
assert '(hb : TableLower)' in Path('SignedCredit.log').read_text()
assert 'valid (compute 886)' not in Path('SeedPaths.log').read_text()
assert 'Earlier' not in Path('SeedPaths.log').read_text()
assert '(hn : 4 ≤ n) (hu : n ≤ 38)' in Path('SeedPaths.log').read_text()
for group, file in zip(groups, ['kernel.log','initialKernel.log'],strict=True):
    lines = Path(file).read_text().splitlines()
    assert sorted(lines) == sorted('replaying '+s for s in group)
assert Path('executable.log').read_text().strip() == 'All 886 G entries match, sum 497981927'
print(len(docs),'Lean modules,',count,'axiom reports,',sum(map(len,groups)),'replays.')
print('Boolean test matched in the runtime. Its truth remains a kernel obligation.')
print('The full volume bound is unresolved.')
