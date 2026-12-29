from pathlib import Path
import re
for f in Path('before').glob('*.md'):
    assert f.read_bytes()==(Path('../erdos142-price-transition/after')/f.name).read_bytes()
    a=(Path('after')/f.name).read_text()
    assert a==(Path('../erdos142-offline')/f.name).read_text()
    b=f.read_text()
    assert a.count('$$')%2==b.count('$$')%2
    for l in set(a.splitlines())-set(b.splitlines()):
        assert l.count('$')%2==0,l
    assert all(h in a for h in b.splitlines() if h.startswith('#'))
    print(f.name,'OK')
s=Path('BT.md').read_text()
assert Path('after/ERDOS_142.md').read_text().count(s)==1
assert list(map(int,re.findall(r'\\tag\{(\d+)\}',s)))==list(range(330,337))
print('BT and tags verified')
