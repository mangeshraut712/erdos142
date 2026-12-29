from pathlib import Path
root=Path('../erdos142-offline')
out=Path('after')
out.mkdir(exist_ok=True)
names=['ERDOS_142.md','FINAL_SOLUTIONS_AND_PROOFS.md','RESEARCH_PLAN.md']
old=[Path('before',n).read_text() for n in names]
for n,v in zip(names,old):
    assert (root/n).read_text() in [v,(out/n).read_text() if (out/n).exists() else v]
book,final,plan=old
def add(s,needle,value):
    assert s.count(needle)==1,needle
    return s.replace(needle,value+needle)
bb='#bb-pair-covers-and-the-cost-of-stopping-the-rounds'
bc='#bc-what-optimality-alone-forces-for-three-terms'
book=add(book,'**27 December update.**',f'''**Packing bounds.** [BB]({bb}) gives a finite upper bound and an inverse estimate for (243). [BC]({bc}) shows that maximum triple-free sets force many rounds at defect $h$ or $2h$. The upper bound needed at the prescribed odd heights remains open.

''')
book=add(book,'| [Other routes]',f'| [BB]({bb}) and [BC]({bc}). Pair covers | (246) controls unused heights. (251) forces one of two defect sizes for triples. | Establish a sufficiently cheap cover for the odd heights. |\n')
book=add(book,'## Evidence and recovery\n',Path('BB.md').read_text().strip()+'\n\n')
book=add(book,'### Checks for BA on',r'''### Checks for BB and BC on 27 December 2026

The [script](../erdos142-paircover-2026-12-27/check.py) enumerated all 492 maximum triple-free sets for $3\le n\le20$ by extending a free prefix in increasing order. Adding $z$ is legal precisely when no earlier selected $y$ has $2y-z$ selected. The search prunes only if even adding every remaining point cannot tie the current best. Independent enumeration of all subsets checks the maximizers through $n=12$.

The [log](../erdos142-paircover-2026-12-27/checks.log) records 3,872 odd-height cases for the translate covers, 10,381 midpoint tests on remaining subsets and 984 exact packing tests at demands one and two for odd heights below $n$ up to nine. In 187 tests the pair restriction strictly reduced the attainable number of heights. The script checks the integer cover construction and the [six distinct-entry supports](FINAL_SOLUTIONS_AND_PROOFS.md#can-genuine-optimizers-support-the-rounds-in-243) at $n=15$. These finite checks do not establish an asymptotic estimate.

''')
final=final.replace('[Latest finite checks]', '[Occupancy checks] · [Latest finite checks](../erdos142-paircover-2026-12-27/checks.log) · [December 26 log]').replace('[Occupancy checks] · ','')
final=add(final,'**27 December update.**','''**Packing test.** [Equations (244)–(252)](#can-genuine-optimizers-support-the-rounds-in-243) show what would follow if a maximal packing stopped early. A maximum set on 15 sites supports three odd rounds. Excluding the required asymptotic packings is still open.

''')
final=add(final,'## What a B1 exception forces across different heights',Path('summary.md').read_text().strip()+'\n\n')
plan=add(plan,'**27 December checkpoint.**',fr'''**Packing checkpoint, 27 December.** Use [BB](ERDOS_142.md{bb}) to seek prices with $T_s=o(M/r_k(M))$ at the original demand $s=\lceil\delta g/(16k)\rceil$. The converse uses $2ks$ and cannot be applied at unchanged demand. For triples check any proposed argument against [BC](ERDOS_142.md{bc}). A successful small odd packing bound must accommodate (252) and distinguish the two multipliers in (251).

''')
import re
for i in range(244,253):
    assert book.count(r'\tag{'+str(i)+'}')==1
for n,v,prev in zip(names,[book,final,plan],old):
    assert all(h in v for h in prev.splitlines() if h.startswith('#'))
    assert v.count('$$')%2==prev.count('$$')%2
    for line in v.splitlines():
        if line in prev:continue
        assert line.count('$')%2==0,line
        for url in re.findall(r'\]\(([^)]+)\)',line):
            path,_,anchor=url.partition('#')
            if path:assert (root/path).exists(),url
            if anchor:
                target=book if path=='ERDOS_142.md' or (not path and n==names[0]) else final
                assert any(re.sub('[^a-z0-9 -]','',h.lstrip('# ').lower()).replace(' ','-')==anchor for h in target.splitlines() if h.startswith('#')),anchor
    (out/n).write_text(v)
for n in names:
    (root/n).write_bytes((out/n).read_bytes())
    assert (root/n).read_bytes()==(out/n).read_bytes()
    print(n,'OK')
