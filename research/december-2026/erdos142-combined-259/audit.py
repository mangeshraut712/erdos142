from pathlib import Path
import re
for n in ['ERDOS_142.md','FINAL_SOLUTIONS_AND_PROOFS.md','RESEARCH_PLAN.md']:
    a=(Path('after')/n).read_text()
    assert a==(Path('../erdos142-offline')/n).read_text()
    b=(Path('before')/n).read_text()
    assert a.count('$$')%2==b.count('$$')%2
    for h in b.splitlines():
        if h.startswith('#'):assert h in a
    for rel in re.findall(r'\]\((\.\./erdos142-combined-259/[^)#]+)',a):
        assert (Path('../erdos142-offline')/rel).is_file()
    for l in a.splitlines():
        if l not in b:
            assert r'\n|' not in l
            assert l.count('$')%2==0
    print(n,'OK',len(a.splitlines())-len(b.splitlines()),'added lines')
book=Path('after/ERDOS_142.md').read_text()
for s in ['BF','BG','BH','BI','BJ','BK','BL','BM']:
    assert Path(s+'.md').read_text().strip() in book
tags=re.findall(r'\\tag\{(\d+)\}',book[book.index('### BF. Eliminating'):book.index('## Evidence and recovery')])
assert [int(t) for t in tags]==list(range(265,289))
print('New tags verified',len(tags))
