from pathlib import Path
import re, subprocess
names={p.name for p in Path('before').glob('*.md')}
assert len(names)==3
def same(d,e):
    return all((e/f).is_file() and (d/f).read_bytes()==(e/f).read_bytes() for f in names)
d=Path('before')
seen=set()
while all((d/f).is_file() for f in names):
    links=[p for p in Path('..').glob('*/after') if p.parent.resolve()!=Path.cwd() and same(d,p)]
    if not links:break
    assert len(links)==1 and links[0] not in seen
    seen.add(links[0])
    d=links[0].parent/'before'
assert len(seen)==13
print(len(seen),'snapshot links verified')
root=Path('../erdos142-offline')
assert same(Path('after'),root)
for f in names:
    a=(root/f).read_text()
    b=(Path('before')/f).read_text()
    assert all(h in a for h in b.splitlines() if h.startswith('#'))
    assert a.count('$$')%2==b.count('$$')%2
    for l in set(a.splitlines())-set(b.splitlines()):
        assert l.count('$')%2==0,l
        for rel in re.findall(r'\]\((\.\./[^)#]+)',l):
            assert (root/rel).is_file(),rel
    print(f,len(a.splitlines())-len(b.splitlines()),'added lines')
bn=Path('BN.md').read_text()
assert (root/'ERDOS_142.md').read_text().count(bn)==1
assert list(map(int,re.findall(r'\\tag\{([0-9]+)\}',bn)))==list(range(289,297))
assert Path('joint17.tex').read_bytes()==subprocess.check_output(['git','-C',str(root),'show','a7b1ae9a85961b61388ea6e60ca9bef9df2559fd:research/continuation/joint17/note.tex'])
print('BN, tags and archived source verified')
