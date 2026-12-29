"""Read-only document checks. Only new links are the subject of this audit."""
from pathlib import Path
from collections import Counter
from urllib.parse import unquote
import re, unicodedata
root=Path('../erdos142-offline')
def slug(h):
    t=re.sub(r'[^\w -]', '',h.lower()).strip().replace(' ','-')
    return t
def anchors(p):
    return [slug(a) for a in re.findall(r'^#+ +(.+)$',p.read_text(),re.M)]
links=0
for p in sorted(Path('after').glob('*.md')):
    current=root/p.name
    assert current.read_bytes()==p.read_bytes()
    prior=Path('before',p.name).read_text()
    data=p.read_text()
    assert prior!=data
    pattern=r'\[[^\]\n]*\]\(([^)\n]+)\)'
    for url in set(re.findall(pattern,data))-set(re.findall(pattern,prior)):
        if '://' in url:
            assert url=='https://arxiv.org/abs/2309.02353'
            continue
        name,_,anchor=unquote(url).partition('#')
        target=(root/name if name else current)
        assert target.exists(),(p,name)
        if anchor:
            assert anchors(target).count(anchor)==1,(target,anchor)
        links+=1
    print(p.name,'new lines',data.count('\n')-prior.count('\n'))
print('new local links checked',links)
text=(root/'ERDOS_142.md').read_text()
for c in 'OPQRSTUVWXYZ':
    src=Path('A'+c+'.md').read_text().strip()
    assert text.count(src)==1
    assert src.count('$$')%2==0
    for i,line in enumerate(src.splitlines(),1):
        assert line==line.rstrip() or not line.strip(),(c,i)
    # Check TeX grouping, ignoring escaped braces.
    level=0
    for char in re.sub(r'\\[{}]','',src):
        level+=int(char=='{')-int(char=='}')
        assert level>=0,c
    assert level==0,(c,level)
for src,target in [('evidence','ERDOS_142'),('summary','FINAL_SOLUTIONS_AND_PROOFS')]:
    assert (root/(target+'.md')).read_text().count(Path(src+'.md').read_text().strip())==1
for num in range(180,239):
    assert text.count('\\tag{'+str(num)+'}')==1,num
assert not re.search(r'(?<!\w)(sorry|admit|axiom)(?!\w)', '\n'.join(p.read_text() for p in Path('.').glob('*.lean') if p.name!='Test.lean'))
print('all 12 sections, summary, evidence and tags (180)-(238) checked')
