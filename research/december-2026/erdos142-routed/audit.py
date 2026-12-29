from pathlib import Path
import re
for f in Path('before').glob('*.md'):
    assert f.read_bytes()==(Path('../erdos142-restoration/after')/f.name).read_bytes()
    a=(Path('after')/f.name).read_text()
    assert a==(Path('../erdos142-insertion/before')/f.name).read_text()
    b=f.read_text()
    assert a.count('$$')%2==b.count('$$')%2
    for l in set(a.splitlines())-set(b.splitlines()):
        assert l.count('$')%2==0,l
    assert all(h in a for h in b.splitlines() if h.startswith('#'))
    print(f.name,'OK')
s=Path('BW.md').read_text()
assert Path('after/ERDOS_142.md').read_text().count(s)==1
assert list(map(int,re.findall(r'\\tag\{(\d+)\}',s)))==list(range(351,357))
print('BW and tags verified')
