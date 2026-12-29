"""Run from the evidence directory with the standard Python library."""
from pathlib import Path
import ast,re,subprocess,hashlib
from collections import Counter
for path in Path('.').glob('*.py'):
    ast.parse(path.read_text())
for script,log,decl,replay,bad in [('lower','lower',204,613,9),('generate','proof',278,1884,16),('pay','pay',463,1389,3),('liftproof','lift',70,1257,7)]:
    proof=subprocess.check_output(['python3',script+'.py'])
    h=hashlib.sha256(proof).hexdigest()
    out=Path(log+'.log').read_text()
    assert h in out and f'{decl} declaration(s) admitted, 0 rejected, 0 with holes' in out
    assert f'checked: {replay} items' in out and '\npassed\n' in out
    assert sum(bool(re.search('TacticRefused|TypeMismatch|NoProofFound',l)) for l in out.splitlines())==bad
    print('AnTT input matches',script,h)
for k,n in [(3,52),(4,48),(5,58),(6,58),(7,62)]:
    lines=[line.split() for line in Path('interval'+str(k)).read_text().splitlines()]
    assert [(int(a),int(b)) for a,b,c,d in lines]==[(k,j) for j in range(k,n+1)]
    print('interval',k,n,sum(int(l[2]) for l in lines))
for f,n in [('full3',86134),('range',149792),('ties.cost',2703),('entire.cost',2703),('tied3',57),('dual.cost',462)]:
    assert sum(1 for line in open(f))==n
    print(f,n)
old=Path('before.md').read_text()
new=Path('after.md').read_text()
oldlines=iter(new.splitlines())
for line in old.splitlines():
    assert any(x==line for x in oldlines),line
for i in range(125,139):assert new.count('\\tag{'+str(i)+'}')==1
assert new.count('\n$$\n')%2==old.count('\n$$\n')%2
assert '```' not in new.split('### AA. Constructing')[1].split('## Evidence and recovery')[0]
for tag in ('AA','AB','AC','AD'):
    assert new.count('### '+tag+'. ')==1
    anchor=re.search(r'\['+tag+r'\. [^]]+\]\(#([a-z-]+)\)',new)[1]
    title=re.search(r'^### ('+tag+r'\. .*)$',new,re.M)[1].lower()
    assert anchor==title.replace('.','').replace(' ','-'),(anchor,title)
print('all earlier lines retained in order, links and tags confirmed')
