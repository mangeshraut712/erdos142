from pathlib import Path
import re
assert __debug__
files={p.stem:p for p in Path().glob('*.lean')}
sequence=[]
for line in Path('verify.sh').read_text().replace('\\\n',' ').splitlines():
    if line.startswith('sh build '):sequence.extend(line.split()[2:])
    if line.startswith('sh lean.sh -j1'):sequence.append('Bills')
    if line.startswith('python3 -B runrows.py --fresh'):
        sequence+=sorted(x for x in files if re.fullmatch(r'Rows\d+',x))+['AllRows']
sequence+=['ExportX','CheckG','CheckCells']
assert set(sequence)==set(files)
built=set()
for x in sequence:
    for dep in re.findall(r'^import (\w+)',files[x].read_text(),re.M):
        assert dep=='Mathlib' or dep in built, (x,dep)
    built.add(x)
rep={line.split()[1] for f in ['kernel.log','more.log','exact.log','replayH.log','replayFinal.log'] for line in Path(f).read_text().splitlines() if line.startswith('replaying ')}
assert len(rep)==84 and {'Final','AllRows'}<=rep
print('ordered',len(built),'replayed',len(rep),'omitted except rows',sorted(x for x in built-rep if not x.startswith('Rows')))
f=Path('final.log').read_text()
assert 'theorem Signed.conditional : Remaining →' in f
assert not re.search(r'error:|sorryAx|warning:',f)
ax=re.findall(r"depends on axioms: \[(.*?)\]",f)
assert len(ax)>=15
for group in ax:
    assert set(group.split(', ')) <= {'propext','Classical.choice','Quot.sound'}
print(len(ax),'dependency lists checked. Conditional premise is present.')
assert len(list(Path('runs').glob('Rows*.txt')))==34
assert 'All 886 G entries match, sum 497981927' in Path('nested.log').read_text()
assert 'credit 663671' in Path('execells.log').read_text()
