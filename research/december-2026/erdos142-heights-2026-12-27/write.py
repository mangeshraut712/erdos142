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
anchor='#ba-removing-repeated-sites-and-extra-linear-relations-at-every-fixed-length'
book=add(book,'**Shared occupancy, 26 December.**',f'''**27 December update.** [BA]({anchor}) selects packings across different heights without using any pair of distinct sites twice. Under AG.2 it removes repeated entries and all additional bounded translation-invariant relations for every fixed progression length. The prime-weight contradiction remains open.

''')
book=add(book,'| [Other routes]',f'| [BA. Different heights]({anchor}) | (239) controls deletions and (243) prevents repeated pairs across heights. | Find an upper bound incompatible with the required packings. |\n')
book=add(book,'## Evidence and recovery\n',Path('BA.md').read_text().strip()+'\n\n')
book=add(book,'### Checks for AO through AZ',r'''### Checks for BA on 27 December 2026

The [finite audit](../erdos142-heights-2026-12-27/check.py) uses integer and rational arithmetic. The [log](../erdos142-heights-2026-12-27/checks.log) records 46,080 tests of (239) on all subsets of ten sites for $3\le k\le7$, 20,810 tests of (240) with small coefficients on alternating patterns, and 22,814 two-copy checks including clipping and removal of a maximal family of source supports. For the pair bound it enumerates words including repetitions at seven odd heights on free subsets of eleven sites, grouped by sign, two positions and their distinct values. It checks the rank bound within each group. These tests do not formalize the asymptotic arguments or prove the external estimate.

''')
final=add(final,'**Exact occupancy.**','''**27 December update.** [Packings across heights](#what-a-b1-exception-forces-across-different-heights) give a necessary condition for every B1 exception. The same pair of sites need never be reused. Under the quantitative hypothesis in AG.2 the words can also be chosen with distinct entries for every fixed $k$.

''')
final=add(final,'## Two-piece joining theorem',Path('summary.md').read_text().strip()+'\n\n')
plan=add(plan,'**Next proof target, 26 December.**',fr'''**27 December checkpoint.** [BA](ERDOS_142.md{anchor}) bounds how many heights can use a fixed pair of sites. The next test is to bound the number of rounds of (243) on an actual maximum free half-set. A useful upper bound must beat the proved lower bound, even after one common deletion. Retain the forced relations of (240) when testing configurations. The quantitative assumption in AG.2 enters only the strengthened version.

''')
for n,v in zip(names,[book,final,plan]):
    v=v.replace('26 December 2026 · Open','27 December 2026 · Open',1)
    assert all(h in v for h in (Path('before')/n).read_text().splitlines() if h.startswith('#'))
    assert v.count('$$')%2==old[names.index(n)].count('$$')%2
    (out/n).write_text(v)
    (root/n).write_text(v)
    print(n,len(v.splitlines())-len(old[names.index(n)].splitlines()),'added lines')
