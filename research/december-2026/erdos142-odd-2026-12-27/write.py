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
bd='#bd-odd-defects-and-bipartite-matchings'
book=add(book,'**Packing bounds.**',f'''**Odd heights.** [BD]({bd}) gives a matching upper bound for odd defects and sharpens the count of active heights per pair for triples. Equation (259) is a sufficient inequality still to be proved.

''')
book=add(book,'| [Other routes]',f'| [BD. Odd heights]({bd}) | (253) optimizes the choice of opposite-parity pairs. (255) bounds the rounds. | Force a small cut or prove (259). |\n')
book=add(book,'## Evidence and recovery\n',Path('BD.md').read_text().strip()+'\n\n')
book=add(book,'### Checks for BB and BC',r'''### Checks for BD on 27 December 2026

The [integer enumeration](../erdos142-odd-2026-12-27/check.py) extends the preceding maximum-set audit. The [log](../erdos142-odd-2026-12-27/checks.log) covers 492 maximum triple-free sets for $3\le n\le20$ and 3,872 odd-height instances with $N=2n$. In 3,109 instances with at most nine supports it enumerates every projection and checks (253) against direct branching for the minimum support cover. Across the full sample the endpoint matching exceeds the optimal cover in 2,020 instances.

For consecutive odd heights below $n$ up to nine it checks 10,400 pair counts against (257). For demands one and two it solves 984 packing problems by search and tests the upper bound with no global pair and every single global pair. In 76 cases a single pair improves the unrounded expression. It also checks the converse construction at $t=6s,a=3s$ and 22,152 instances of the lower estimate at $a=0$. These tests are finite and do not establish (259).

''')
final=final.replace('[Latest finite checks](../erdos142-paircover','[Latest finite checks](../erdos142-odd-2026-12-27/checks.log) · [Pair cover checks](../erdos142-paircover')
final=add(final,'**Packing test.**','''**Odd heights.** [A matching upper bound](#an-upper-bound-at-the-prescribed-odd-heights) applies directly to (243). It improves finite examples. The quantitative estimate needed for all B1 sequences is open.

''')
final=add(final,'## Can genuine optimizers support',Path('summary.md').read_text().strip()+'\n\n')
plan=add(plan,'**Packing checkpoint, 27 December.**',f'''**Odd heights checkpoint, 27 December.** [BD](ERDOS_142.md{bd}) optimizes projections onto opposite-parity pairs. The exact identity (253) means that replacing a cover by a matching still requires an arithmetic estimate. Seek a specific projection and cut costing less than $\\delta g-b_h/2$ on one full clipped height, or a common pair set and cuts meeting (259). Use (257) for consecutive odd heights in the triple case.

''')
import re
for i in range(253,260):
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
