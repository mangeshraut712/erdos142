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
bf='#bf-eliminating-internal-words-with-one-common-deletion'
bg='#bg-simultaneous-saturation-on-a-whole-arithmetic-progression'
bh='#bh-the-exact-saving-from-sharing-deletions'
book=add(book,'**Testing (259).**',f'''**Combined covers.** [BF]({bf}) removes internal words using one common deletion under the density estimate. [BG]({bg}) forces simultaneous rounds throughout a subprogression under B1. [BH]({bh}) computes the exact saving from sharing. The crossing upper bound remains open.

''')
book=add(book,'| [Other routes]',f'| [BF]({bf}), [BG]({bg}) and [BH]({bh}). Combined cost | (266) bounds a pair by $k$ heights. (272) gives the exact saving. | Find an independent upper bound for a crossing cover or prove (273). |\n')
book=add(book,'| [Other routes]','| [BI. Index distances](#bi-which-crossing-words-can-share-a-pair) | (275) constrains shared pairs. (278) prices the residual words. | Bound the cost of thinning the crossing family at a single height. |\n')
book=add(book,'| [Other routes]',r'''| [BJ. Low degrees](#bj-a-direct-upper-bound-by-removing-low-degree-sites) and [BK. Opposite costs](#bk-identical-joint-residues-can-give-opposite-combined-costs) | (279) upper-bounds the combined price. (284) separates sources with identical residues. | Use optimality to control the surviving rows. |
| [BL. Exchanges](#bl-exchanging-sites-while-preserving-genuine-optimality) and [BM. Directed cuts](#bm-a-directed-cut-bound-over-genuine-optimizers) | (287) and (288) allow a choice among genuine optima. | Prove a saving at the demand and lengths specified by B1. |
''')
book=add(book,'**Combined covers.**','''**Switching optimizers.** [BM](#bm-a-directed-cut-bound-over-genuine-optimizers) gives a directed cut certificate for (259). The finite case succeeds after a switch between genuine maxima. The uniform B1 estimate remains open.

''')
book=add(book,'## Evidence and recovery\n',''.join(Path(n+'.md').read_text().strip()+'\n\n' for n in ['BF','BG','BH','BI','BJ','BK','BL','BM']))
book=add(book,'### Checks for BE',Path('evidence.md').read_text().strip()+'\n\n')
final=final.replace('[Latest finite checks](../erdos142-columns','[Latest finite checks](../erdos142-combined-259/README.md) · [Column checks](../erdos142-columns')
final=add(final,'## Testing inequality (259)',Path('summary2.md').read_text().strip()+'\n\n'+Path('summary.md').read_text().strip()+'\n\n')
plan=add(plan,'**Testing (259).**',f'''**Combined cost checkpoint.** [BF](ERDOS_142.md{bf}) restricts the search to a source with distinct residues where a pair is active on at most $k$ heights. Seek a direct arithmetic construction covering the realized crossing words at one height for less than $ks$ sites before using up the common deletion budget. On other moduli use [BH](ERDOS_142.md{bh}) to measure savings net of both excess costs. Optimizing one side first can lose the only saving. [BG](ERDOS_142.md{bg}) shows what any proof via lack of simultaneous packings must overcome.

''')
plan=add(plan,'**Combined cost checkpoint.**',r'''**Switching checkpoint.** [BM](ERDOS_142.md#bm-a-directed-cut-bound-over-genuine-optimizers) lets a directed cut choose among genuine maximum sources. Test both parents and the allowed switches. Use the true height multiplicity after switching. The first target is a cut in (288) with the height payments included and total below (259). Alternatively seek the bound (287) using grouped payment events. The examples in BK and BL rule out recovering the exact cost from marginal residue counts alone.

''')
final=add(final,'**Testing (259).**','''**Inequality (259) remains open.** The [switching argument, (279)–(288)](#a-combined-cover-after-switching-optimizers) shows that switching between genuine maximum sets can turn equality into a strict saving at finite test demand. The [common-deletion argument, (265)–(278)](#the-combined-cost-in-259) shows that, under the density estimate and a hypothetical B1 failure, the crossing words alone force the entire cap on selected heights. A proof of the required upper bound still has to contradict that conclusion using optimality at the same length.

''')
import re
for i in range(265,289):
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
for n,v in zip(names,[book,final,plan]):
    (out/n).write_text(v)
for n in names:
    (root/n).write_bytes((out/n).read_bytes())
    assert (root/n).read_bytes()==(out/n).read_bytes()
    print(n,'OK')
