"""Check the local evidence. Lean and leanchecker perform the proof checks."""
from pathlib import Path
import re
import names as checked_names
if not __debug__:
    raise RuntimeError('Use unoptimized Python')
names=Path('modules').read_text().split()
assert sorted(names)==sorted(p.stem for p in Path('.').glob('*.lean'))
checked=set()
reports=0
assert names==checked_names.names
for n in names:
    s=Path(n+'.lean').read_text()
    for dep in re.findall(r'^import ([\w.]+)',s,re.M):
        assert dep in checked or Path('..',dep+'.lean').exists() or any(Path(d,dep+'.lean').exists() for d in ('../..','../../..','../../../nested')),dep
    assert not re.search(r'\b(sorry|sorryAx|admit|unsafe|axiom|native_decide|ofReduceBool|ofReduceNat|extern|implemented_by|run_tac|run_elab)\b',s),n
    assert Path(n+'.olean').is_file(), n
    log=Path('logs',n).read_text()
    assert log.startswith('checking '+n+'\n')
    assert not re.search(r'error:|warning:|timeout|failed|sorryAx',log,re.I),n
    expected=re.findall(r'^#print axioms (\w+)',s,re.M)
    listed=re.findall(r"^'([\w.]+)' (?:depends on axioms: \[(.*?)\]|does not depend on any axioms)$",log,re.M)
    namespace='' if n=='RunFast' else 'Signed.Lower.'
    assert expected and [i for i,_ in listed]==[namespace+i for i in expected],n
    for i,a in listed:
        assert not a or set(a.split(', '))<={'propext','Quot.sound','Classical.choice'},i
    reports+=len(listed)
    checked.add(n)

replayed=[s for p in sorted(Path('logs').glob('replay*')) for s in p.read_text().splitlines()]
expected_replay=sorted('replaying '+n for n in names)
assert sorted(replayed)==expected_replay, (set(expected_replay)-set(replayed),set(replayed)-set(expected_replay))
print(len(names),'Lean modules,',reports,'axiom reports, full replay coverage.')
assert 'concreteRate (panel : PanelTarget) (cash : CellTarget) (ret : Retained)' in Path('logs/ConcreteP').read_text()
assert '(terminal : ZEnvelope tableHigh)' in Path('logs/ConcreteP').read_text()
assert 'sampleBlock : block 1990 0 32 = 76754175885024424' in Path('CellBlocks.lean').read_text()
assert 'theorem directEq : direct = fast rowTable' in Path('QuickSum.lean').read_text()
assert 'theorem cellEquiv : CellTarget ↔ 663671 ≤ deposit' in Path('FastProof.lean').read_text()
assert 'tallyNat spanR 5000 = 22095093' in Path('CellSpan.lean').read_text()
assert 'CellTarget ↔ 95504571954347776000000 ≤ eligibleTotal' in Path('CellSpan.lean').read_text()
if Path('logs/experiment').is_file():
    assert Path("logs/experiment").read_bytes()==Path("logs/experimentRepeat").read_bytes()
    entries=Path('logs/experiment').read_text().splitlines()
    assert entries[-2:]==['raw 95504669097619953346909','credit 663671']
    assert int(entries[-2].split()[1])*10**9//(4000*10**12*64*562123001)==663671
statement=Path('logs/StaticPanels').read_text()
assert 'rateFromStep (groundBound : GroundTarget) (cash : CellTarget) (step : RetainedStep) (high : HighTarget)' in statement
assert '(terminal : ZEnvelope tableHigh)' in statement
assert '(562123 / 1000000 * ↑m) ^ d ≤ ↑A.card' in statement
seq=Path('logs/sequential').read_text().splitlines()
assert seq[0]=='imported parents'
assert all(re.fullmatch(r'replayed \w+ \([1-9][0-9]* declarations\)',x) for x in seq[1:]),seq[-4:]
assert [x.split()[1] for x in seq[1:]]==names
print('Sequential kernel replay also covered every local module.')
print('GroundTarget, CellTarget, RetainedStep, HighTarget and ZEnvelope tableHigh are explicit hypotheses.')
